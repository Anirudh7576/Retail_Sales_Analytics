
import json
import shutil

from pathlib import Path
from datetime import date

from scripts.common.file_utils import PROJECT_ROOT

from scripts.common.tax_config import (
    HISTORICAL_TAX_START_DATE,
    HISTORICAL_TAX_END_DATE,
    TAX_EFFECTIVE_START_DATE,
    TAX_EFFECTIVE_END_DATE,
    CATEGORY_TAX_RATE,
    TAX_SOURCE,
    MIN_TAX_RATE,
    MAX_TAX_RATE,
)

from scripts.validation.master_validation_config import (
    MASTER_DATA_DIR,
    MASTER_FILES,
)

from scripts.common.logger import logger


OUTPUT_FILE = (
    PROJECT_ROOT / "data" / "config" / "product_tax_rates.json"
)

BACKUP_FILE = OUTPUT_FILE.with_suffix(".json.bak")


def load_master_data(dataset_name: str) -> list:
    """Load an explicitly configured approved master file."""

    file_path = (
        PROJECT_ROOT
        / MASTER_DATA_DIR
        / MASTER_FILES[dataset_name]
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Master file not found: {file_path}"
        )

    with file_path.open("r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list) or not records:
        raise ValueError(
            f"Invalid or empty master dataset: {dataset_name}"
        )

    return records


def load_existing_tax_config() -> list:
    """Load the existing approved synthetic tax configuration."""

    if not OUTPUT_FILE.exists():
        raise FileNotFoundError(
            f"Existing tax configuration not found: {OUTPUT_FILE}"
        )

    with OUTPUT_FILE.open("r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list) or not records:
        raise ValueError(
            "Existing tax configuration is invalid or empty."
        )

    logger.info(
        f"Existing tax records loaded: {len(records)}"
    )

    return records


def generate_historical_tax_config(
    products: list,
    subcategories: list,
    existing_records: list,
) -> list:
    """Generate historical synthetic tax records for 2025."""

    subcategory_category_map = {
        record["subcategory_id"]: record["category_id"]
        for record in subcategories
    }

    existing_product_map = {
        record["product_id"]: record
        for record in existing_records
    }

    if len(existing_product_map) != len(existing_records):
        raise ValueError(
            "Existing configuration contains duplicate product records."
        )

    historical_records = []

    next_tax_rate_id = max(
        record["tax_rate_id"]
        for record in existing_records
    ) + 1

    for product in products:

        product_id = product["product_id"]

        existing_record = existing_product_map.get(product_id)

        if existing_record is None:
            raise ValueError(
                f"Existing tax configuration missing product: {product_id}"
            )

        subcategory_id = product["subcategory_id"]

        category_id = subcategory_category_map.get(
            subcategory_id
        )

        if category_id is None:
            raise ValueError(
                f"Category not found for product {product_id}"
            )

        if (
            existing_record["category_id"] != category_id
            or existing_record["tax_rate_pct"]
            != CATEGORY_TAX_RATE.get(category_id)
        ):
            raise ValueError(
                f"Existing tax configuration mismatch for product {product_id}"
            )

        historical_record = {
            "tax_rate_id": next_tax_rate_id,
            "product_id": product_id,
            "category_id": category_id,
            "tax_rate_pct": existing_record["tax_rate_pct"],
            "effective_start_date": (
                HISTORICAL_TAX_START_DATE.isoformat()
            ),
            "effective_end_date": (
                HISTORICAL_TAX_END_DATE.isoformat()
            ),
            "tax_source": TAX_SOURCE,
        }

        historical_records.append(historical_record)

        next_tax_rate_id += 1

    return historical_records


def validate_product_tax_config(
    tax_records: list,
    products: list,
) -> bool:
    """Validate tax records, product coverage and effective periods."""

    errors = []

    required_fields = [
        "tax_rate_id",
        "product_id",
        "category_id",
        "tax_rate_pct",
        "effective_start_date",
        "effective_end_date",
        "tax_source",
    ]

    seen_tax_ids = set()
    product_periods = {}

    expected_product_ids = {
        product["product_id"]
        for product in products
    }

    for index, record in enumerate(tax_records):

        missing_fields = [
            field for field in required_fields
            if field not in record or record[field] is None
        ]

        if missing_fields:
            errors.append(
                f"Record {index}: Missing fields {missing_fields}"
            )
            continue

        tax_id = record["tax_rate_id"]

        if tax_id in seen_tax_ids:
            errors.append(
                f"Duplicate tax_rate_id: {tax_id}"
            )

        seen_tax_ids.add(tax_id)

        product_id = record["product_id"]

        try:
            tax_rate = record["tax_rate_pct"]

            if (
                isinstance(tax_rate, bool)
                or not isinstance(tax_rate, (int, float))
                or not MIN_TAX_RATE <= tax_rate <= MAX_TAX_RATE
            ):
                errors.append(
                    f"Invalid tax rate for product {product_id}"
                )

            start_date = date.fromisoformat(
                record["effective_start_date"]
            )

            end_date = date.fromisoformat(
                record["effective_end_date"]
            )

            if start_date > end_date:
                errors.append(
                    f"Invalid effective dates for product {product_id}"
                )

            product_periods.setdefault(
                product_id, []
            ).append((start_date, end_date))

        except (ValueError, TypeError):
            errors.append(
                f"Invalid rate or date for product {product_id}"
            )

    actual_product_ids = set(product_periods)

    missing_products = expected_product_ids - actual_product_ids
    unexpected_products = actual_product_ids - expected_product_ids

    if missing_products:
        errors.append(
            f"Missing product configurations: {len(missing_products)}"
        )

    if unexpected_products:
        errors.append(
            f"Unknown product references: {len(unexpected_products)}"
        )

    for product_id, periods in product_periods.items():

        if len(periods) != 2:
            errors.append(
                f"Product {product_id}: Expected 2 tax periods, "
                f"found {len(periods)}"
            )
            continue

        periods.sort(key=lambda period: period[0])

        first_period = periods[0]
        second_period = periods[1]

        if first_period[1] >= second_period[0]:
            errors.append(
                f"Overlapping tax periods for product {product_id}"
            )

    if errors:
        for error in errors:
            logger.error(error)

        raise ValueError(
            f"Tax configuration validation failed: {len(errors)} errors"
        )

    logger.info(
        "Product tax configuration validation successful."
    )

    return True


def save_tax_config(records: list) -> None:
    """Back up existing configuration and save validated records."""

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    if OUTPUT_FILE.exists():
        shutil.copy2(
            OUTPUT_FILE,
            BACKUP_FILE
        )

        logger.info(
            f"Existing configuration backed up: {BACKUP_FILE}"
        )

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            records,
            file,
            indent=4,
            ensure_ascii=False
        )

    logger.info(
        f"Tax configuration saved: {OUTPUT_FILE}"
    )


def main():

    logger.info(
        "Historical product tax configuration generation started."
    )

    products = load_master_data("products")
    subcategories = load_master_data("subcategories")

    existing_records = load_existing_tax_config()

    logger.info(
        f"Loaded products: {len(products)}"
    )

    historical_records = generate_historical_tax_config(
        products,
        subcategories,
        existing_records,
    )

    combined_records = (
        existing_records + historical_records
    )

    validate_product_tax_config(
        combined_records,
        products,
    )

    save_tax_config(combined_records)

    logger.info(
        f"Existing records preserved: {len(existing_records)}"
    )

    logger.info(
        f"Historical records generated: {len(historical_records)}"
    )

    logger.info(
        f"Total tax records: {len(combined_records)}"
    )

    logger.info(
        "Historical product tax configuration completed successfully."
    )


if __name__ == "__main__":
    main()
