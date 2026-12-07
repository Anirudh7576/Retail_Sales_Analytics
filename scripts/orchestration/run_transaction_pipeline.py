import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict

from scripts.common.file_utils import PROJECT_ROOT
from scripts.common.transaction_config import TARGET_ORDER_COUNT
from scripts.common.generation_manifest import (
    create_manifest,
    verify_output_files
)

def run_stage(command: list) -> None:
    """Run a pipeline stage and stop immediately if it fails."""
    print("\\n" + "=" * 65, flush=True)
    print("RUNNING:", " ".join(command), flush=True)
    print("=" * 65, flush=True)

    subprocess.run(command, cwd=PROJECT_ROOT, check=True)

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the FMCG transaction generation pipeline."
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=TARGET_ORDER_COUNT,
        help="Number of orders to generate (default: {}).".format(
            TARGET_ORDER_COUNT
        ),
    )

    args = parser.parse_args()

    if args.limit <= 0:
        parser.error("--limit must be greater than zero.")

    # One shared batch ID keeps every output from this run linked together.
    batch_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    output_root = PROJECT_ROOT / "data" / "generated" / "transactions"

    orders_file = output_root / "orders" / "orders_{}.csv".format(batch_id)
    order_items_file = (
        output_root / "order_items" / "order_items_{}.csv".format(batch_id)
    )
    invoices_file = output_root / "invoices" / "invoices_{}.csv".format(batch_id)
    sales_file = output_root / "sales" / "sales_{}.csv".format(batch_id)
    reconciled_file = (
        output_root
        / "orders_reconciled"
        / "orders_reconciled_{}.csv".format(batch_id)
    )

    # Ensure every output directory exists before invoking the generators.
    for file_path in (
        orders_file,
        order_items_file,
        invoices_file,
        sales_file,
        reconciled_file,
    ):
        file_path.parent.mkdir(parents=True, exist_ok=True)

    python = sys.executable

    # 1. Generate orders.
    run_stage([
        python,
        "-m",
        "scripts.data_generation.transactions.generate_orders",
        "--limit",
        str(args.limit),
        "--output-file",
        str(orders_file),
    ])

    # 2. Generate order items from this exact batch's orders.
    run_stage([
        python,
        "-m",
        "scripts.data_generation.transactions.generate_order_items",
        "--orders-file",
        str(orders_file),
        "--output-file",
        str(order_items_file),
    ])

    # 3. Generate invoices and sales from this exact batch.
    run_stage([
        python,
        "-m",
        "scripts.data_generation.transactions.generate_invoices",
        "--orders-file",
        str(orders_file),
        "--order-items-file",
        str(order_items_file),
        "--invoices-output-file",
        str(invoices_file),
        "--sales-output-file",
        str(sales_file),
    ])

    # 4. Reconcile order statuses.
    run_stage([
        python,
        "-m",
        "scripts.validation.reconcile_order_status",
        "--orders-file",
        str(orders_file),
        "--order-items-file",
        str(order_items_file),
        "--invoices-file",
        str(invoices_file),
        "--sales-file",
        str(sales_file),
        "--output-file",
        str(reconciled_file),
    ])

    # 5. Verify outputs before recording a successful batch.
    transaction_files = {
        "orders": orders_file,
        "order_items": order_items_file,
        "invoices": invoices_file,
        "sales": sales_file,
        "reconciled_orders": reconciled_file,
    }
    verify_output_files(transaction_files)

    # 6. Create the manifest only after every stage and output check succeeds.
    manifest_file = create_manifest(
        batch_id=batch_id,
        order_count_requested=args.limit,
        transaction_files=transaction_files,
        project_root= PROJECT_ROOT
    )

    print("\\n" + "=" * 65)
    print("TRANSACTION PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 65)
    print("Batch ID: {}".format(batch_id))
    print("Requested orders: {:,}".format(args.limit))
    print("Manifest: {}".format(manifest_file))

    for dataset, file_path in transaction_files.items():
        print("{}: {}".format(dataset, file_path))


if __name__ == "__main__":
    main()
