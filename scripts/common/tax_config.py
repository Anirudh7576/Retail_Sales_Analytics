
"""
Synthetic tax configuration for FMCG transaction testing.

IMPORTANT:
These rates are illustrative test values.
They are NOT verified GST rates or legal tax classifications.
"""

from scripts.common.transaction_config import(
    TRANSACTION_END_DATE,
    MAX_DELIVERY_DAYS
)

from datetime import date,timedelta

# Historical synthetic configuration
HISTORICAL_TAX_START_DATE = date(2025,1,1)
HISTORICAL_TAX_END_DATE = date(2025,12,31)


# Current synthetic Tax configuration
TAX_EFFECTIVE_START_DATE = date(2026, 1, 1)
TAX_EFFECTIVE_END_DATE = (
    TRANSACTION_END_DATE
    + timedelta(days=MAX_DELIVERY_DAYS)
)

CATEGORY_TAX_RATE = {
    1: 5.00,
    2: 12.00,
    3: 18.00,
    4: 28.00,
}

TAX_SOURCE = "SYNTHETIC_TEST_DATA"

MIN_TAX_RATE = 0.00
MAX_TAX_RATE = 100.00
