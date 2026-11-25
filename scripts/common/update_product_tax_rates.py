import json
import shutil

from pathlib import Path

from scripts.common.transaction_config import (
    TRANSACTION_END_DATE,
    MAX_DELIVERY_DAYS,
)

from datetime import timedelta


PROJECT_ROOT = Path(__file__).resolve().parents[2]

TAX_CONFIG_FILE = (
    PROJECT_ROOT
    / "data"
    / "config"
    / "product_tax_rates.json"
)

TAX_EFFECTIVE_END_DATE = (
    TRANSACTION_END_DATE
    + timedelta(days=MAX_DELIVERY_DAYS)
)


def update_tax_effective_dates():

    with open(
        TAX_CONFIG_FILE,
        "r",
        encoding="utf-8",
    ) as file:
        records = json.load(file)

    if not isinstance(records, list) or len(records) != 525:
        raise ValueError(
            f"Expected 525 tax records, found {len(records)}"
        )

    product_ids = [
        record["product_id"]
        for record in records
    ]

    if len(product_ids) != len(set(product_ids)):
        raise ValueError("Duplicate product IDs found.")

    # Keep a backup before modifying the original.
    backup_file = TAX_CONFIG_FILE.with_suffix(".json.bak")

    shutil.copy2(TAX_CONFIG_FILE, backup_file)

    updated_date = TAX_EFFECTIVE_END_DATE.isoformat()

    for record in records:

        start_date = record["effective_start_date"]

        if start_date > updated_date:
            raise ValueError(
                f"Invalid effective date for "
                f"product {record['product_id']}"
            )

        record["effective_end_date"] = updated_date

    # Save updated JSON.
    with open(
        TAX_CONFIG_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            records,
            file,
            indent=4,
        )

    print("Tax configuration updated successfully.")
    print(f"Records updated: {len(records)}")
    print(f"Effective end date: {updated_date}")
    print(f"Backup created: {backup_file}")


if __name__ == "__main__":
    update_tax_effective_dates()