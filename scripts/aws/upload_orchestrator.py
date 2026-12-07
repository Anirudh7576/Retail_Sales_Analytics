
import argparse
import json
import logging
import re
from pathlib import Path, PurePosixPath

from scripts.aws.s3_uploader import (
    S3_BUCKET_NAME,
    create_s3_client,
    upload_file_to_s3,
)


# --------------------------------------------------
# Configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

REQUIRED_TRANSACTION_FILES = {
    "orders": "orders",
    "order_items": "order_items",
    "invoices": "invoices",
    "sales": "sales",
    "reconciled_orders": "orders_reconciled",
}

logger = logging.getLogger(__name__)


# --------------------------------------------------
# Load and Validate Manifest
# --------------------------------------------------

def load_manifest(manifest_path: Path) -> dict:
    """Load a successful transaction generation manifest."""

    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"Manifest file not found: {manifest_path}"
        )

    with manifest_path.open("r", encoding="utf-8") as file:
        manifest = json.load(file)

    if manifest.get("status") != "SUCCESS":
        raise ValueError(
            "Upload rejected. Manifest status must be SUCCESS."
        )

    batch_id = manifest.get("batch_id")

    if not batch_id or not re.fullmatch(r"[A-Za-z0-9_-]+", batch_id):
        raise ValueError(
            f"Invalid batch_id in manifest: {batch_id}"
        )

    files = manifest.get("files")

    if not isinstance(files, dict):
        raise ValueError("Manifest 'files' must be a dictionary.")

    missing_files = (
        set(REQUIRED_TRANSACTION_FILES) - set(files)
    )

    if missing_files:
        raise ValueError(
            f"Manifest is missing transaction files: "
            f"{sorted(missing_files)}"
        )

    return manifest


# --------------------------------------------------
# Resolve and Validate Local Files
# --------------------------------------------------

def resolve_transaction_file(file_metadata: dict) -> Path:
    """Resolve a manifest file path safely within the project."""

    if not isinstance(file_metadata, dict):
        raise ValueError("Invalid transaction file metadata.")

    relative_path = file_metadata.get("path")

    if not relative_path or not isinstance(relative_path, str):
        raise ValueError("Transaction file metadata has no valid path.")

    path = Path(relative_path)

    if path.is_absolute():
        raise ValueError(
            f"Absolute paths are not allowed in the manifest: {path}"
        )

    resolved_path = (PROJECT_ROOT / path).resolve()

    try:
        resolved_path.relative_to(PROJECT_ROOT.resolve())
    except ValueError as exc:
        raise ValueError(
            f"Manifest path is outside the project: {relative_path}"
        ) from exc

    if not resolved_path.is_file():
        raise FileNotFoundError(
            f"Transaction output not found: {resolved_path}"
        )

    if resolved_path.stat().st_size == 0:
        raise ValueError(
            f"Transaction output is empty: {resolved_path}"
        )

    return resolved_path


# --------------------------------------------------
# Upload Transaction Files
# --------------------------------------------------

def upload_transaction_files(
    manifest: dict,
    s3_client,
    bucket_name: str,
    s3_prefix: str,
) -> list[str]:
    """Upload all required transaction files for one batch."""

    batch_id = manifest["batch_id"]
    uploaded_uris = []

    for manifest_key, folder_name in REQUIRED_TRANSACTION_FILES.items():

        file_metadata = manifest["files"][manifest_key]
        local_file = resolve_transaction_file(file_metadata)

        s3_key = str(
            PurePosixPath(s3_prefix)
            / "batches"
            / batch_id
            / folder_name
            / local_file.name
        )

        logger.info(
            "Uploading %s",
            local_file.name,
        )

        uploaded_uri = upload_file_to_s3(
            local_file_path=str(local_file),
            s3_key=s3_key,
            bucket_name=bucket_name,
            s3_client=s3_client,
        )

        uploaded_uris.append(uploaded_uri)

        logger.info(
            "Upload completed: %s",
            uploaded_uri,
        )

    return uploaded_uris


# --------------------------------------------------
# Upload Manifest Last
# --------------------------------------------------

def upload_batch_manifest(
    manifest_path: Path,
    batch_id: str,
    s3_client,
    bucket_name: str,
    s3_prefix: str,
) -> str:
    """Publish the manifest only after all transaction files upload."""

    s3_key = str(
        PurePosixPath(s3_prefix)
        / "batches"
        / batch_id
        / "manifest.json"
    )

    return upload_file_to_s3(
        local_file_path=str(manifest_path),
        s3_key=s3_key,
        bucket_name=bucket_name,
        s3_client=s3_client,
    )


# --------------------------------------------------
# Main
# --------------------------------------------------

def main():

    parser = argparse.ArgumentParser(
        description="Upload a successful transaction batch to AWS S3."
    )

    parser.add_argument(
        "--manifest-file",
        required=True,
        help="Path to the successful transaction manifest.",
    )

    parser.add_argument(
        "--s3-prefix",
        default="transactions",
        help="Destination prefix inside the S3 bucket.",
    )

    parser.add_argument(
        "--bucket-name",
        default=S3_BUCKET_NAME,
        help="Destination S3 bucket.",
    )

    args = parser.parse_args()

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
    )

    manifest_path = Path(args.manifest_file)

    if not manifest_path.is_absolute():
        manifest_path = PROJECT_ROOT / manifest_path

    manifest_path = manifest_path.resolve()

    try:
        # 1. Load and validate manifest
        manifest = load_manifest(manifest_path)
        batch_id = manifest["batch_id"]

        logger.info("Starting S3 upload for batch: %s", batch_id)

        # 2. Validate manifest path is inside project
        try:
            manifest_path.relative_to(PROJECT_ROOT.resolve())
        except ValueError as exc:
            raise ValueError(
                "Manifest must be located inside the project directory."
            ) from exc

        # 3. Create one reusable S3 client
        s3_client = create_s3_client()

        # 4. Upload transaction files
        uploaded_uris = upload_transaction_files(
            manifest=manifest,
            s3_client=s3_client,
            bucket_name=args.bucket_name,
            s3_prefix=args.s3_prefix,
        )

        # 5. Upload manifest last
        manifest_uri = upload_batch_manifest(
            manifest_path=manifest_path,
            batch_id=batch_id,
            s3_client=s3_client,
            bucket_name=args.bucket_name,
            s3_prefix=args.s3_prefix,
        )

        logger.info("All transaction files uploaded successfully.")
        logger.info("Transaction files uploaded: %d", len(uploaded_uris))
        logger.info("Manifest uploaded: %s", manifest_uri)
        logger.info("Batch upload completed: %s", batch_id)

    except Exception:
        logger.exception("Transaction batch upload failed.")
        raise


if __name__ == "__main__":
    main()
