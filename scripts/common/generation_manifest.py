
import csv
import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Dict

from scripts.common.transaction_config import TAX_CONFIG_FILE
from scripts.validation.master_validation_config import (
    MASTER_DATA_DIR,
    MASTER_FILES,
)

def build_configuration_metadata(project_root: Path) -> Dict:
    config_file = project_root / TAX_CONFIG_FILE

    if not config_file.is_file():
        raise FileNotFoundError(
            f"Tax configuration file not found: {config_file}"
        )

    if config_file.stat().st_size == 0:
        raise ValueError(
            f"Tax configuration file is empty: {config_file}"
        )

    return {
        "product_tax_rates": {
            "path": config_file.relative_to(project_root).as_posix(),
            "size_bytes": config_file.stat().st_size,
            "sha256": calculate_sha256(config_file),
        }
    }

def calculate_sha256(file_path: Path) -> str:
    """Calculate the SHA256 checksum of a file."""
    sha256 = hashlib.sha256()

    with file_path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def count_csv_records(file_path: Path) -> int:
    """Count CSV data records, excluding the header."""
    with file_path.open(
        "r",
        encoding="utf-8-sig",
        newline="",
    ) as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            raise ValueError(
                "CSV file does not contain a header: {}".format(file_path)
            )

        return sum(1 for _ in reader)


def verify_output_files(transaction_files: Dict[str, Path]) -> None:
    """Verify that all expected CSV outputs exist and contain records."""
    for dataset, file_path in transaction_files.items():

        if not file_path.is_file():
            raise FileNotFoundError(
                "{} output was not created: {}".format(dataset, file_path)
            )

        if file_path.stat().st_size == 0:
            raise ValueError(
                "{} output is empty: {}".format(dataset, file_path)
            )

        record_count = count_csv_records(file_path)

        if record_count == 0:
            raise ValueError(
                "{} contains no data records: {}".format(dataset, file_path)
            )

def build_master_data_metadata(project_root: Path) -> Dict:
    """Capture metadata for all approved master-data files."""

    master_data_metadata = {}

    master_data_dir = project_root / MASTER_DATA_DIR

    for dataset, relative_path in MASTER_FILES.items():

        file_path = master_data_dir / relative_path

        if not file_path.is_file():
            raise FileNotFoundError(
                "Approved master file not found: {}".format(file_path)
            )

        if file_path.stat().st_size == 0:
            raise ValueError(
                "Approved master file is empty: {}".format(file_path)
            )

        master_data_metadata[dataset] = {
            "path": file_path.relative_to(project_root).as_posix(),
            "size_bytes": file_path.stat().st_size,
            "sha256": calculate_sha256(file_path),
        }

    return master_data_metadata

def create_manifest(
    batch_id: str,
    order_count_requested: int,
    transaction_files: Dict[str, Path],
    project_root: Path,
) -> Path:
    """Create a manifest after all transaction stages succeed."""

    files_metadata = {}

    for dataset, file_path in transaction_files.items():

        if not file_path.is_file():
            raise FileNotFoundError(
                "{} output was not created: {}".format(dataset, file_path)
            )

        record_count = count_csv_records(file_path)

        files_metadata[dataset] = {
            "path": file_path.relative_to(project_root).as_posix(),
            "record_count": record_count,
            "size_bytes": file_path.stat().st_size,
            "sha256": calculate_sha256(file_path),
        }
    master_data_metadata = build_master_data_metadata(project_root)
    configuration_metadata = build_configuration_metadata(project_root)
    manifest = {
        "batch_id": batch_id,
        "status": "SUCCESS",
        "created_at": datetime.now().astimezone().isoformat(),
        "order_count_requested": order_count_requested,
        "master_data" : master_data_metadata,
        "files": files_metadata,
        "configuration" : configuration_metadata
    }

    manifest_dir = (
        project_root / "data" / "manifests" / "transactions"
    )
    manifest_dir.mkdir(parents=True, exist_ok=True)

    manifest_file = manifest_dir / "batch_{}.json".format(batch_id)
    temporary_file = manifest_file.with_suffix(".json.tmp")

    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=4)
        file.write("\n")

    # Publish the manifest only after the temporary file is complete.
    temporary_file.replace(manifest_file)

    return manifest_file
