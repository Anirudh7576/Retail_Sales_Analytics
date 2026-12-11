
"""
Create an auditable freeze manifest for approved master datasets.

Run from project root:
python -m scripts.validation.freeze_master_data
"""

import hashlib
import json
import sys

from datetime import datetime, timezone
from pathlib import Path

from scripts.validation.master_validation_config import (
    MASTER_DATA_DIR,
    MASTER_FILES,
)

from scripts.validation.validate_all_master_data import (
    MasterDataValidator,
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]

MANIFEST_FILE = (
    PROJECT_ROOT
    / MASTER_DATA_DIR
    / "master_freeze_manifest.json"
)


def calculate_sha256(file_path, chunk_size=1024 * 1024):
    """Calculate SHA-256 without loading the entire file into memory."""

    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        while chunk := file.read(chunk_size):
            sha256.update(chunk)

    return sha256.hexdigest()


def get_approved_file_paths():
    """Resolve only explicitly configured master files."""

    return {
        dataset_name: (
            PROJECT_ROOT
            / MASTER_DATA_DIR
            / relative_path
        )
        for dataset_name, relative_path in MASTER_FILES.items()
    }


def build_manifest(validator, file_hashes):
    """Build the master-data freeze manifest."""

    datasets = {}

    for dataset_name, file_path in get_approved_file_paths().items():

        datasets[dataset_name] = {
            "file_path": file_path.relative_to(
                PROJECT_ROOT
            ).as_posix(),
            "record_count": validator.record_counts[dataset_name],
            "file_size_bytes": file_path.stat().st_size,
            "sha256": file_hashes[dataset_name],
        }

    total_records = sum(validator.record_counts.values())

    return {
        "manifest_version": "1.0",
        "created_at_utc": datetime.now(
            timezone.utc
        ).isoformat(timespec="seconds"),
        "validation": {
            "status": "PASSED",
            "dataset_count": len(datasets),
            "total_records": total_records,
            "error_count": len(validator.errors),
            "warning_count": len(validator.warnings),
        },
        "datasets": datasets,
    }


def write_manifest(manifest):
    """Write manifest atomically without overwriting an existing freeze."""

    if MANIFEST_FILE.exists():
        raise FileExistsError(
            f"Freeze manifest already exists: {MANIFEST_FILE}\n"
            "Do not overwrite an approved freeze accidentally."
        )

    temporary_file = MANIFEST_FILE.with_suffix(".tmp")

    try:
        with temporary_file.open(
            "w",
            encoding="utf-8",
        ) as file:
            json.dump(
                manifest,
                file,
                indent=4,
                ensure_ascii=False,
            )

        temporary_file.replace(MANIFEST_FILE)

    finally:
        if temporary_file.exists():
            temporary_file.unlink()


def main():

    print("\n========== MASTER DATA FREEZE PROCESS ==========\n")

    file_paths = get_approved_file_paths()

    # Capture checksums before validation.
    hashes_before = {}

    for dataset_name, file_path in file_paths.items():

        if file_path.is_file():
            hashes_before[dataset_name] = calculate_sha256(
                file_path
            )

    # Run the existing consolidated validation.
    validator = MasterDataValidator()
    validation_success = validator.run()

    if not validation_success:
        print("\nFREEZE ABORTED: Master validation failed.")
        sys.exit(1)

    # Confirm that every configured dataset was loaded.
    expected_datasets = set(MASTER_FILES)
    loaded_datasets = set(validator.record_counts)

    if expected_datasets != loaded_datasets:
        print("\nFREEZE ABORTED: Dataset loading is incomplete.")
        sys.exit(1)

    # Recalculate checksums and detect changes during validation.
    hashes_after = {}

    for dataset_name, file_path in file_paths.items():

        if not file_path.is_file():
            print(
                f"\nFREEZE ABORTED: File missing: {file_path}"
            )
            sys.exit(1)

        current_hash = calculate_sha256(file_path)

        if hashes_before.get(dataset_name) != current_hash:
            print(
                f"\nFREEZE ABORTED: File changed during validation: "
                f"{dataset_name}"
            )
            sys.exit(1)

        hashes_after[dataset_name] = current_hash

    # Build and save the manifest.
    manifest = build_manifest(
        validator,
        hashes_after,
    )

    try:
        write_manifest(manifest)
    except (OSError, FileExistsError) as exc:
        print(f"\nFREEZE FAILED: {exc}")
        sys.exit(1)

    print("\n========== MASTER DATA FREEZE SUMMARY ==========")
    print(f"Validation status : {manifest['validation']['status']}")
    print(f"Datasets frozen   : {manifest['validation']['dataset_count']}")
    print(f"Total records     : {manifest['validation']['total_records']:,}")
    print(f"Errors            : {manifest['validation']['error_count']}")
    print(f"Warnings          : {manifest['validation']['warning_count']}")
    print(f"Manifest          : {MANIFEST_FILE}")

    print("\nMASTER DATA FREEZE COMPLETED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
