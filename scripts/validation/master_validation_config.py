
import argparse
import hashlib
import json
import logging
import re
import tempfile

from pathlib import Path, PurePosixPath

from botocore.exceptions import ClientError

from scripts.aws.s3_uploader import (
    S3_BUCKET_NAME,
    create_s3_client,
    upload_file_to_s3,
)

from scripts.validation.master_validation_config import (
    MASTER_DATA_DIR,
    MASTER_FILES,
)


# --------------------------------------------------
# Configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DEFAULT_MASTER_FREEZE_MANIFEST = (
    Path(MASTER_DATA_DIR) / "master_freeze_manifest.json"
)

DEFAULT_TAX_CONFIG_FILE = Path(
    "data/config/product_tax_rates.json"
)

REQUIRED_TRANSACTION_FILES = {
    "orders": "orders",
    "order_items": "order_items",
    "invoices": "invoices",
    "sales": "sales",
    "reconciled_orders": "orders_reconciled",
}

logger = logging.getLogger(__name__)


# --------------------------------------------------
# General Path and S3 Helpers
# --------------------------------------------------

def resolve_project_path(relative_or_absolute_path: str) -> Path:
    """Resolve a path and ensure it stays inside the project."""

    path = Path(relative_or_absolute_path)

    if not path.is_absolute():
        path = PROJECT_ROOT / path

    resolved_path = path.resolve()

    try:
        resolved_path.relative_to(PROJECT_ROOT.resolve())
    except ValueError as exc:
        raise ValueError(
            f"Path is outside the project directory: {path}"
        ) from exc

    return resolved_path


def validate_s3_prefix(prefix: str) -> str:
    """Validate and normalize an S3 prefix."""

    prefix = prefix.strip().strip("/")

    if not prefix:
        raise ValueError("S3 prefix cannot be empty.")

    path = PurePosixPath(prefix)

    if (
        path.is_absolute()
        or "\\" in prefix
        or ".." in path.parts
    ):
        raise ValueError(f"Invalid S3 prefix: {prefix}")

    return str(path)


def calculate_file_metadata(file_path: Path) -> dict:
    """Return file size and SHA-256."""

    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return {
        "file_size_bytes": file_path.stat().st_size,
        "sha256": sha256.hexdigest(),
    }


# --------------------------------------------------
# S3 Idempotency
# --------------------------------------------------

def get_existing_s3_object(
    s3_client,
    bucket_name: str,
    s3_key: str,
):
    """
    Return S3 object metadata if the object exists.

    Return None only when the object genuinely does not exist.
    Permission and other AWS errors are propagated.
    """

    try:
        return s3_client.head_object(
            Bucket=bucket_name,
            Key=s3_key,
        )

    except ClientError as exc:

        error_code = exc.response.get(
            "Error", {}
        ).get("Code")

        status_code = exc.response.get(
            "ResponseMetadata", {}
        ).get("HTTPStatusCode")

        if error_code in {"404", "NoSuchKey", "NotFound"}:
            return None

        if status_code == 404:
            return None

        raise


def upload_or_skip_master_file(
    local_file: Path,
    s3_key: str,
    s3_client,
    bucket_name: str,
) -> str:
    """
    Upload a master file only if it is absent.

    If it already exists, its size and SHA-256 metadata
    must match the frozen local file.
    """

    metadata = calculate_file_metadata(local_file)

    existing_object = get_existing_s3_object(
        s3_client=s3_client,
        bucket_name=bucket_name,
        s3_key=s3_key,
    )

    if existing_object is not None:

        existing_size = existing_object["ContentLength"]

        existing_sha256 = existing_object.get(
            "Metadata", {}
        ).get("sha256")

        if (
            existing_size != metadata["file_size_bytes"]
            or existing_sha256 != metadata["sha256"]
        ):
            raise ValueError(
                f"Existing S3 master object does not match "
                f"the frozen local file: {s3_key}. "
                "Refusing to overwrite the frozen release."
            )

        logger.info(
            "Master file already exists and matches. Skipping: %s",
            s3_key,
        )

        return f"s3://{bucket_name}/{s3_key}"

    logger.info("Uploading master file: %s", local_file.name)

    return upload_file_to_s3(
        local_file_path=str(local_file),
        s3_key=s3_key,
        bucket_name=bucket_name,
        s3_client=s3_client,
    )


# --------------------------------------------------
# Load and Validate Master Freeze Manifest
# --------------------------------------------------

def load_master_freeze_manifest(
    manifest_path: Path,
) -> dict:
    """Validate the approved master freeze manifest."""

    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"Master freeze manifest not found: {manifest_path}"
        )

    with manifest_path.open("r", encoding="utf-8") as file:
        manifest = json.load(file)

    validation = manifest.get("validation", {})

    if validation.get("status") != "PASSED":
        raise ValueError(
            "Master upload rejected. "
            "Freeze manifest validation status must be PASSED."
        )

    if (
        validation.get("error_count") != 0
        or validation.get("warning_count") != 0
    ):
        raise ValueError(
            "Master upload rejected. "
            "Freeze manifest contains errors or warnings."
        )

    datasets = manifest.get("datasets")

    if not isinstance(datasets, dict):
        raise ValueError(
            "Master freeze manifest must contain a datasets dictionary."
        )

    if set(datasets) != set(MASTER_FILES):
        raise ValueError(
            "Master freeze manifest datasets do not match "
            "MASTER_FILES in master_validation_config.py. "
            f"Expected={sorted(MASTER_FILES)}, "
            f"Actual={sorted(datasets)}"
        )

    if validation.get("dataset_count") != len(MASTER_FILES):
        raise ValueError(
            "Master dataset count does not match the approved configuration."
        )

    total_records = 0

    for dataset_name, relative_file in MASTER_FILES.items():

        dataset_metadata = datasets[dataset_name]

        expected_path = (
            PurePosixPath(MASTER_DATA_DIR) / relative_file
        ).as_posix()

        manifest_path_value = dataset_metadata.get("file_path")

        if manifest_path_value != expected_path:
            raise ValueError(
                f"Frozen path mismatch for {dataset_name}. "
                f"Expected={expected_path}, "
                f"Manifest={manifest_path_value}"
            )

        local_file = resolve_project_path(expected_path)

        if not local_file.is_file():
            raise FileNotFoundError(
                f"Approved master file not found: {local_file}"
            )

        actual_metadata = calculate_file_metadata(local_file)

        expected_size = dataset_metadata.get("file_size_bytes")
        expected_sha256 = dataset_metadata.get("sha256")

        if actual_metadata["file_size_bytes"] != expected_size:
            raise ValueError(
                f"File size differs from freeze manifest: {dataset_name}"
            )

        if actual_metadata["sha256"] != expected_sha256:
            raise ValueError(
                f"SHA-256 differs from freeze manifest: {dataset_name}. "
                "The approved master file may have changed."
            )

        record_count = dataset_metadata.get("record_count")

        if not isinstance(record_count, int) or record_count < 0:
            raise ValueError(
                f"Invalid record_count for master dataset: {dataset_name}"
            )

        total_records += record_count

    if total_records != validation.get("total_records"):
        raise ValueError(
            "Total master record count does not match the freeze manifest."
        )

    logger.info(
        "Master freeze validation passed. Datasets=%d, Records=%d",
        len(MASTER_FILES),
        total_records,
    )

    return manifest


# --------------------------------------------------
# Build Master Release Upload Items
# --------------------------------------------------

def build_master_upload_items(
    freeze_manifest: dict,
    tax_config_path: Path,
    master_prefix: str,
) -> list[dict]:
    """Build the exact approved master and tax-config upload list."""

    upload_items = []

    for dataset_name, relative_file in MASTER_FILES.items():

        local_path = resolve_project_path(
            (
                PurePosixPath(MASTER_DATA_DIR)
                / relative_file
            ).as_posix()
        )

        dataset_metadata = freeze_manifest["datasets"][dataset_name]

        s3_key = str(
            PurePosixPath(master_prefix)
            / PurePosixPath(relative_file)
        )

        upload_items.append({
            "dataset": dataset_name,
            "local_path": local_path,
            "s3_key": s3_key,
            "record_count": dataset_metadata["record_count"],
            **calculate_file_metadata(local_path),
        })

    if not tax_config_path.is_file():
        raise FileNotFoundError(
            f"Product tax configuration not found: {tax_config_path}"
        )

    if tax_config_path.stat().st_size == 0:
        raise ValueError(
            "Product tax configuration file is empty."
        )

    tax_metadata = calculate_file_metadata(tax_config_path)

    tax_s3_key = str(
        PurePosixPath(master_prefix)
        / "config"
        / "product_tax_rates.json"
    )

    upload_items.append({
        "dataset": "product_tax_rates",
        "local_path": tax_config_path,
        "s3_key": tax_s3_key,
        "record_count": None,
        **tax_metadata,
    })

    return upload_items


# --------------------------------------------------
# Build and Publish Master Manifest
# --------------------------------------------------

def build_master_s3_manifest(
    freeze_manifest: dict,
    upload_items: list[dict],
) -> dict:
    """Create a release manifest describing all uploaded master files."""

    files = {}

    for item in upload_items:

        files[item["dataset"]] = {
            "file_path": str(
                item["local_path"].relative_to(PROJECT_ROOT)
            ).replace("\\", "/"),
            "s3_key": item["s3_key"],
            "record_count": item["record_count"],
            "file_size_bytes": item["file_size_bytes"],
            "sha256": item["sha256"],
        }

    return {
        "manifest_version": "1.0",
        "release": "v1",
        "source_freeze_manifest": {
            "manifest_version": freeze_manifest["manifest_version"],
            "created_at_utc": freeze_manifest["created_at_utc"],
            "validation": freeze_manifest["validation"],
        },
        "files": files,
    }


def upload_master_manifest_last(
    master_manifest: dict,
    s3_client,
    bucket_name: str,
    master_prefix: str,
) -> str:
    """Publish the master release manifest after all files are verified."""

    s3_key = str(
        PurePosixPath(master_prefix) / "master_manifest.json"
    )

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".json",
            delete=False,
        ) as temporary_file:

            json.dump(
                master_manifest,
                temporary_file,
                indent=4,
                ensure_ascii=False,
                sort_keys=True,
            )

            temporary_path = Path(temporary_file.name)

        return upload_or_skip_master_file(
            local_file=temporary_path,
            s3_key=s3_key,
            s3_client=s3_client,
            bucket_name=bucket_name,
        )

    finally:
        if temporary_path and temporary_path.exists():
            temporary_path.unlink()


# --------------------------------------------------
# Upload Master Release
# --------------------------------------------------

def upload_master_release(
    freeze_manifest_path: Path,
    tax_config_path: Path,
    s3_client,
    bucket_name: str,
    master_prefix: str,
) -> list[str]:
    """Upload frozen master datasets and tax config as one release."""

    freeze_manifest = load_master_freeze_manifest(
        freeze_manifest_path
    )

    upload_items = build_master_upload_items(
        freeze_manifest=freeze_manifest,
        tax_config_path=tax_config_path,
        master_prefix=master_prefix,
    )

    uploaded_uris = []

    logger.info(
        "Starting master release upload. Files=%d",
        len(upload_items),
    )

    # Upload all master datasets and tax config first.
    for item in upload_items:

        uploaded_uri = upload_or_skip_master_file(
            local_file=item["local_path"],
            s3_key=item["s3_key"],
            s3_client=s3_client,
            bucket_name=bucket_name,
        )

        uploaded_uris.append(uploaded_uri)

    # Publish the release manifest only after all files
    # have been uploaded or verified as existing.
    master_manifest = build_master_s3_manifest(
        freeze_manifest=freeze_manifest,
        upload_items=upload_items,
    )

    master_manifest_uri = upload_master_manifest_last(
        master_manifest=master_manifest,
        s3_client=s3_client,
        bucket_name=bucket_name,
        master_prefix=master_prefix,
    )

    logger.info(
        "Master release upload completed. Files=%d",
        len(uploaded_uris),
    )
    logger.info(
        "Master manifest published: %s",
        master_manifest_uri,
    )

    return uploaded_uris


# --------------------------------------------------
# Load and Validate Transaction Manifest
# --------------------------------------------------

def load_manifest(manifest_path: Path) -> dict:
    """Load a successful transaction generation manifest."""

    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"Transaction manifest file not found: {manifest_path}"
        )

    with manifest_path.open("r", encoding="utf-8") as file:
        manifest = json.load(file)

    if manifest.get("status") != "SUCCESS":
        raise ValueError(
            "Transaction upload rejected. Manifest status must be SUCCESS."
        )

    batch_id = manifest.get("batch_id")

    if not batch_id or not re.fullmatch(r"[A-Za-z0-9_-]+", batch_id):
        raise ValueError(
            f"Invalid batch_id in manifest: {batch_id}"
        )

    files = manifest.get("files")

    if not isinstance(files, dict):
        raise ValueError("Manifest 'files' must be a dictionary.")

    missing_files = set(REQUIRED_TRANSACTION_FILES) - set(files)

    if missing_files:
        raise ValueError(
            f"Manifest is missing transaction files: "
            f"{sorted(missing_files)}"
        )

    return manifest


# --------------------------------------------------
# Resolve and Validate Transaction Files
# --------------------------------------------------

def resolve_transaction_file(file_metadata: dict) -> Path:
    """Resolve a transaction file safely within the project."""

    if not isinstance(file_metadata, dict):
        raise ValueError("Invalid transaction file metadata.")

    relative_path = file_metadata.get("path")

    if not relative_path or not isinstance(relative_path, str):
        raise ValueError(
            "Transaction file metadata has no valid path."
        )

    path = Path(relative_path)

    if path.is_absolute():
        raise ValueError(
            f"Absolute paths are not allowed in the manifest: {path}"
        )

    resolved_path = resolve_project_path(relative_path)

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

        logger.info("Uploading transaction file: %s", local_file.name)

        uploaded_uri = upload_file_to_s3(
            local_file_path=str(local_file),
            s3_key=s3_key,
            bucket_name=bucket_name,
            s3_client=s3_client,
        )

        uploaded_uris.append(uploaded_uri)

        logger.info("Upload completed: %s", uploaded_uri)

    return uploaded_uris


# --------------------------------------------------
# Upload Transaction Manifest Last
# --------------------------------------------------

def upload_batch_manifest(
    manifest_path: Path,
    batch_id: str,
    s3_client,
    bucket_name: str,
    s3_prefix: str,
) -> str:
    """Publish the transaction manifest after all batch files upload."""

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
        description=(
            "Upload frozen master data and a successful "
            "transaction batch to AWS S3."
        )
    )

    parser.add_argument(
        "--manifest-file",
        required=True,
        help="Path to the successful transaction manifest.",
    )

    parser.add_argument(
        "--master-freeze-manifest-file",
        default=str(DEFAULT_MASTER_FREEZE_MANIFEST),
        help="Path to the approved master freeze manifest.",
    )

    parser.add_argument(
        "--tax-config-file",
        default=str(DEFAULT_TAX_CONFIG_FILE),
        help="Path to product_tax_rates.json.",
    )

    parser.add_argument(
        "--master-prefix",
        default="master/v1",
        help="Destination prefix for the frozen master release.",
    )

    parser.add_argument(
        "--s3-prefix",
        default="transactions",
        help="Destination prefix for transaction batches.",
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

    try:
        # 1. Resolve and validate local manifest paths.
        transaction_manifest_path = resolve_project_path(
            args.manifest_file
        )

        master_freeze_manifest_path = resolve_project_path(
            args.master_freeze_manifest_file
        )

        tax_config_path = resolve_project_path(
            args.tax_config_file
        )

        master_prefix = validate_s3_prefix(args.master_prefix)
        transaction_prefix = validate_s3_prefix(args.s3_prefix)

        # 2. Validate the transaction manifest before uploading.
        transaction_manifest = load_manifest(
            transaction_manifest_path
        )

        batch_id = transaction_manifest["batch_id"]

        logger.info(
            "Starting combined S3 upload. Batch ID: %s",
            batch_id,
        )

        # 3. Create one reusable S3 client.
        s3_client = create_s3_client()

        # 4. Upload or verify the frozen master release.
        master_uris = upload_master_release(
            freeze_manifest_path=master_freeze_manifest_path,
            tax_config_path=tax_config_path,
            s3_client=s3_client,
            bucket_name=args.bucket_name,
            master_prefix=master_prefix,
        )

        # 5. Upload transaction files.
        transaction_uris = upload_transaction_files(
            manifest=transaction_manifest,
            s3_client=s3_client,
            bucket_name=args.bucket_name,
            s3_prefix=transaction_prefix,
        )

        # 6. Publish transaction manifest last.
        transaction_manifest_uri = upload_batch_manifest(
            manifest_path=transaction_manifest_path,
            batch_id=batch_id,
            s3_client=s3_client,
            bucket_name=args.bucket_name,
            s3_prefix=transaction_prefix,
        )

        # 7. Final summary.
        logger.info("Combined S3 upload completed successfully.")
        logger.info("Master files verified/uploaded: %d", len(master_uris))
        logger.info(
            "Transaction files uploaded: %d",
            len(transaction_uris),
        )
        logger.info(
            "Master release prefix: s3://%s/%s/",
            args.bucket_name,
            master_prefix,
        )
        logger.info(
            "Transaction batch: s3://%s/%s/batches/%s/",
            args.bucket_name,
            transaction_prefix,
            batch_id,
        )
        logger.info(
            "Transaction manifest: %s",
            transaction_manifest_uri,
        )

    except Exception:
        logger.exception("Combined S3 upload failed.")
        raise


if __name__ == "__main__":
    main()
