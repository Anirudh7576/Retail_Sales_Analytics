
"""
Generate FMCG secondary-sales order headers.

Initial test:
python -m scripts.data_generation.transactions.generate_orders --limit 100

Full generation:
python -m scripts.data_generation.transactions.generate_orders --limit 100000
"""

import argparse
import csv
import random

from datetime import date, datetime, time, timedelta
from pathlib import Path

from scripts.common.file_utils import PROJECT_ROOT
from scripts.common.logger import logger

from scripts.common.transaction_config import (
    TRANSACTION_START_DATE,
    TRANSACTION_END_DATE,
    TARGET_ORDER_COUNT,
    RANDOM_SEED,
    ORDER_ID_PREFIX,
    TRANSACTION_OUTPUT_DIR,
    ORDER_CANCELLATION_RATE,
    MIN_DELIVERY_DAYS,
    MAX_DELIVERY_DAYS,
)

from scripts.validation.master_validation_config import (
    MASTER_DATA_DIR,
    MASTER_FILES,
)


OUTPUT_DIR = (
    PROJECT_ROOT
    / TRANSACTION_OUTPUT_DIR
    / "orders"
)

OUTPUT_COLUMNS = [
    "order_id",
    "retailer_id",
    "distributor_id",
    "sales_channel_id",
    "order_date",
    "requested_delivery_date",
    "order_status",
    "created_at",
    "updated_at",
]


def load_master_data(dataset_name: str) -> list:
    """Load a master dataset using its explicitly configured file."""

    relative_path = MASTER_FILES[dataset_name]

    file_path = (
        PROJECT_ROOT
        / MASTER_DATA_DIR
        / relative_path
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Master data file not found: {file_path}"
        )

    import json

    with file_path.open("r", encoding="utf-8") as file:
        records = json.load(file)

    if not isinstance(records, list) or not records:
        raise ValueError(
            f"Invalid or empty master dataset: {dataset_name}"
        )

    return records


def parse_master_date(value: str) -> date:
    """Convert an ISO date string into datetime.date."""

    if not isinstance(value, str):
        raise ValueError(f"Expected date string, received {value!r}")

    return date.fromisoformat(value[:10])


def load_transaction_dates(date_records: list) -> list:
    """Select valid transaction dates from the date dimension."""

    transaction_dates = []

    for record in date_records:

        if not isinstance(record, dict):
            continue

        transaction_date = parse_master_date(
            record["full_date"]
        )

        if (
            TRANSACTION_START_DATE
            <= transaction_date
            <= TRANSACTION_END_DATE
        ):
            transaction_dates.append(transaction_date)

    transaction_dates = sorted(set(transaction_dates))

    if not transaction_dates:
        raise ValueError(
            "No date-dimension records found in the transaction period."
        )

    expected_days = (
        TRANSACTION_END_DATE - TRANSACTION_START_DATE
    ).days + 1

    if len(transaction_dates) != expected_days:
        raise ValueError(
            f"Date dimension coverage is incomplete. "
            f"Expected {expected_days} dates, "
            f"found {len(transaction_dates)}."
        )

    return transaction_dates

def prepare_mappings(
    mappings: list,
    retailer_ids: set,
    distributor_ids: set,
) -> dict:
    """Validate mappings and group them by retailer."""

    mappings_by_retailer = {}

    for index, record in enumerate(mappings):

        retailer_id = str(record["retailer_id"]).strip()
        distributor_id = str(record["distributor_id"]).strip()

        if retailer_id not in retailer_ids:
            raise ValueError(
                f"Mapping record {index}: "
                f"Unknown retailer_id {retailer_id}"
            )

        if distributor_id not in distributor_ids:
            raise ValueError(
                f"Mapping record {index}: "
                f"Unknown distributor_id {distributor_id}"
            )

        start_date = parse_master_date(
            record["effective_start_date"]
        )

        end_date = parse_master_date(
            record["effective_end_date"]
        )

        if start_date > end_date:
            raise ValueError(
                f"Mapping record {index}: Invalid effective period."
            )

        mappings_by_retailer.setdefault(
            retailer_id, []
        ).append({
            "distributor_id": distributor_id,
            "effective_start_date": start_date,
            "effective_end_date": end_date,
        })

    if not mappings_by_retailer:
        raise ValueError("No valid mappings found.")

    return mappings_by_retailer



def get_active_mappings(
    order_date: date,
    mappings_by_retailer: dict,
    cache: dict,
) -> tuple:
    """Get active retailer-distributor mappings for a date."""

    if order_date not in cache:

        active_mappings_by_retailer = {}

        for retailer_id, retailer_mappings in mappings_by_retailer.items():

            active_mappings = [
                mapping
                for mapping in retailer_mappings
                if (
                    mapping["effective_start_date"]
                    <= order_date
                    <= mapping["effective_end_date"]
                )
            ]

            if active_mappings:
                active_mappings_by_retailer[retailer_id] = (
                    active_mappings
                )

        active_retailer_ids = list(
            active_mappings_by_retailer.keys()
        )

        if not active_retailer_ids:
            raise ValueError(
                f"No active retailer mappings for {order_date}"
            )

        cache[order_date] = (
            active_retailer_ids,
            active_mappings_by_retailer,
        )

    return cache[order_date]



def generate_order_record(
    order_number: int,
    order_date: date,
    active_retailer_ids: list,
    active_mappings_by_retailer: dict,
    sales_channel_ids: list,
    rng: random.Random,
) -> dict:
    """Generate one order header using uniform retailer selection."""

    order_id = (
        f"{ORDER_ID_PREFIX}-{order_number:06d}"
    )

    # Step 1: Select retailer uniformly.
    retailer_id = rng.choice(active_retailer_ids)

    # Step 2: Select one of its active distributors.
    retailer_mappings = active_mappings_by_retailer[
        retailer_id
    ]

    selected_mapping = rng.choice(retailer_mappings)

    distributor_id = selected_mapping["distributor_id"]

    # Step 3: Select sales channel.
    sales_channel_id = rng.choice(
        sales_channel_ids
    )

    # Step 4: Generate delivery date.
    delivery_days = rng.randint(
        MIN_DELIVERY_DAYS,
        MAX_DELIVERY_DAYS,
    )

    requested_delivery_date = (
        order_date + timedelta(days=delivery_days)
    )

    # Do not cap delivery date at December 31.
    # The order date is restricted to the transaction year.

    # Step 5: Generate order status.
    order_status = (
        "CANCELLED"
        if rng.random() < ORDER_CANCELLATION_RATE
        else "CONFIRMED"
    )

    # Step 6: Generate order timestamp.
    order_time = time(
        hour=rng.randint(8, 19),
        minute=rng.choice([0, 15, 30, 45]),
        second=rng.randint(0, 59),
    )

    created_at = datetime.combine(
        order_date,
        order_time,
    )

    return {
        "order_id": order_id,
        "retailer_id": retailer_id,
        "distributor_id": distributor_id,
        "sales_channel_id": sales_channel_id,
        "order_date": order_date.isoformat(),
        "requested_delivery_date": (
            requested_delivery_date.isoformat()
        ),
        "order_status": order_status,
        "created_at": created_at.isoformat(
            sep=" ",
            timespec="seconds",
        ),
        "updated_at": created_at.isoformat(
            sep=" ",
            timespec="seconds",
        ),
    }


def validate_orders(
    orders: list,
    retailer_ids: set,
    distributor_ids: set,
    sales_channel_ids: set,
    mappings_by_retailer: dict,
) -> bool:
    """Validate order headers and active retailer assignments."""

    errors = []
    seen_order_ids = set()

    for order in orders:

        order_id = order["order_id"]
        retailer_id = order["retailer_id"]
        distributor_id = order["distributor_id"]

        if order_id in seen_order_ids:
            errors.append(f"Duplicate order_id: {order_id}")

        seen_order_ids.add(order_id)

        if retailer_id not in retailer_ids:
            errors.append(f"Invalid retailer_id in {order_id}")

        if distributor_id not in distributor_ids:
            errors.append(f"Invalid distributor_id in {order_id}")

        if order["sales_channel_id"] not in sales_channel_ids:
            errors.append(f"Invalid sales_channel_id in {order_id}")

        order_date = parse_master_date(order["order_date"])

        delivery_date = parse_master_date(
            order["requested_delivery_date"]
        )

        if not (
            TRANSACTION_START_DATE
            <= order_date
            <= TRANSACTION_END_DATE
        ):
            errors.append(
                f"Order date outside configured period: {order_id}"
            )

        delivery_days = (delivery_date - order_date).days

        if not (
            MIN_DELIVERY_DAYS
            <= delivery_days
            <= MAX_DELIVERY_DAYS
        ):
            errors.append(
                f"Invalid delivery lead time in {order_id}: "
                f"{delivery_days} days"
            )

        if order["order_status"] not in {
            "CONFIRMED",
            "CANCELLED",
        }:
            errors.append(
                f"Invalid initial order status: {order_id}"
            )

        retailer_mappings = mappings_by_retailer.get(
            retailer_id, []
        )

        valid_assignment = any(
            mapping["distributor_id"] == distributor_id
            and mapping["effective_start_date"] <= order_date
            <= mapping["effective_end_date"]
            for mapping in retailer_mappings
        )

        if not valid_assignment:
            errors.append(
                f"Invalid or inactive retailer-distributor mapping "
                f"in {order_id}"
            )

    if errors:

        for error in errors[:50]:
            logger.error(error)

        raise ValueError(
            f"Order validation failed: {len(errors)} errors."
        )

    logger.info(
        f"Order validation successful. Records: {len(orders):,}"
    )

    return True

def save_orders(
    orders: list,
    output_file: Path | None = None
) -> Path:
    """Save generated orders and return the exact output path."""

    if output_file is None:
        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        output_file = (
            OUTPUT_DIR / f"orders_{timestamp}.csv"
        )

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with output_file.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=OUTPUT_COLUMNS
        )

        writer.writeheader()
        writer.writerows(orders)

    logger.info(
        f"Orders saved successfully: {output_file}"
    )

    return output_file

def main():

    parser = argparse.ArgumentParser(
        description="Generate FMCG secondary-sales orders."
    )

    parser.add_argument(
        "--output-file",
        type=Path,
        default=None,
        help="Optional explicit output path for the generated orders"
    )

    parser.add_argument(
        "--limit",
        type=int,
        default=TARGET_ORDER_COUNT,
        help="Number of orders to generate.",
    )

    args = parser.parse_args()

    if args.limit <= 0:
        parser.error("--limit must be greater than zero.")

    if args.limit > TARGET_ORDER_COUNT:
        parser.error(
            f"--limit cannot exceed {TARGET_ORDER_COUNT:,}."
        )

    logger.info("Order generation started.")

    rng = random.Random(RANDOM_SEED)

    # Load master data.
    retailers = load_master_data("retailers")
    distributors = load_master_data("distributors")
    sales_channels = load_master_data("sales_channels")
    mappings = load_master_data(
        "distributor_retailer_mappings"
    )
    dates = load_master_data("dates")

    retailer_ids = {
        str(record["retailer_id"]).strip()
        for record in retailers
    }

    distributor_ids = {
        str(record["distributor_id"]).strip()
        for record in distributors
    }

    sales_channel_ids = [
        str(record["sales_channel_id"]).strip()
        for record in sales_channels
    ]

    if not sales_channel_ids:
        raise ValueError("No sales channels found in master data.")

    transaction_dates = load_transaction_dates(dates)

    mappings_by_retailer = prepare_mappings(
        mappings,
        retailer_ids,
        distributor_ids
    )

    logger.info(
        f"Loaded retailers: {len(retailer_ids):,}"
    )

    logger.info(
        f"Loaded distributors: {len(distributor_ids):,}"
    )

    logger.info(
        f"Loaded transaction dates: {len(transaction_dates):,}"
    )

    logger.info(
    f"Loaded distributor-retailer mappings: "
    f"{sum(len(items) for items in mappings_by_retailer.values()):,}"
    )

    logger.info(
    f"Retailers with mappings: {len(mappings_by_retailer):,}"
    )

    # Assign dates first, then process orders grouped by date.
    # This avoids retaining a large active-mapping dictionary for every
    # transaction date in memory during 100,000-order generation.
    order_numbers_by_date = {}

    for order_number in range(1, args.limit + 1):
        order_date = rng.choice(transaction_dates)
        order_numbers_by_date.setdefault(order_date, []).append(
            order_number
        )

    # Preallocate by order number so the final CSV remains in order-ID order.
    # generate_order_record() creates each record; there is no separate
    # generate_orders() function in this module.
    orders = [None] * args.limit
    generated_count = 0

    for order_date, order_numbers in order_numbers_by_date.items():

        (
            active_retailer_ids,
            active_mappings_by_retailer,
        ) = get_active_mappings(
            order_date,
            mappings_by_retailer,
            # Each date is processed only once, so do not retain all
            # date-specific active-mapping dictionaries in memory.
            cache={},
        )

        for order_number in order_numbers:

            order = generate_order_record(
                order_number=order_number,
                order_date=order_date,
                active_retailer_ids=active_retailer_ids,
                active_mappings_by_retailer=active_mappings_by_retailer,
                sales_channel_ids=sales_channel_ids,
                rng=rng,
            )

            orders[order_number - 1] = order
            generated_count += 1

            if generated_count % 10000 == 0:
                logger.info(
                    f"Generated orders: {generated_count:,}/{args.limit:,}"
                )

    validate_orders(
        orders=orders,
        retailer_ids=retailer_ids,
        distributor_ids=distributor_ids,
        sales_channel_ids=set(sales_channel_ids),
        mappings_by_retailer=mappings_by_retailer,
    )

    orders_file = save_orders(
        orders=orders,
        output_file=args.output_file,
    )

    logger.info(f"Generated orders file: {orders_file}")

if __name__ == "__main__":
    main()
