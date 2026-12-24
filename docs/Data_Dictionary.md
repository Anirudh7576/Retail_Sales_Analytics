# India FMCG Sales & Supply Chain Analytics


## 1. Master Data Dictionary

### 1.1 BRANDS

Brand reference information.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| BRAND_ID | NUMBER | No | Unique brand identifier. |
| BRAND_NAME | TEXT | No | Display name of the brand. |
| BRAND_DESCRIPTION | TEXT | No | Business description of the brand. |
| SOURCE_FILE | TEXT | Yes | Name or path of the source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version associated with the row. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.2 CATEGORIES

Top-level FMCG product categories.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| CATEGORY_ID | NUMBER | No | Unique category identifier. |
| CATEGORY_NAME | TEXT | No | Category name. |
| CATEGORY_DESCRIPTION | TEXT | No | Description of the category. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.3 DATES

Calendar and fiscal date reference data.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| DATE_ID | NUMBER | No | Date identifier, typically represented as YYYYMMDD. |
| FULL_DATE | DATE | No | Actual calendar date. |
| DAY | NUMBER | No | Day of month. |
| DAY_NAME | TEXT | No | Name of the weekday. |
| WEEK | NUMBER | No | Calendar week number. |
| MONTH | NUMBER | No | Calendar month number. |
| MONTH_NAME | TEXT | No | Calendar month name. |
| QUARTER | TEXT | No | Calendar quarter label. |
| YEAR | NUMBER | No | Calendar year. |
| FISCAL_QUARTER | TEXT | No | Fiscal quarter label. |
| FISCAL_YEAR | TEXT | No | Fiscal year label. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.4 DISTRIBUTORS

Distributor business entities.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| DISTRIBUTOR_ID | NUMBER | No | Unique distributor identifier. |
| DISTRIBUTOR_NAME | TEXT | No | Distributor name. |
| GEOGRAPHY_ID | NUMBER | No | Reference to GEOGRAPHY. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.5 DISTRIBUTOR_RETAILER_MAPPINGS

Effective-dated assignment of retailers to distributors.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| MAPPING_ID | NUMBER | No | Unique distributor-retailer mapping identifier. |
| DISTRIBUTOR_ID | NUMBER | No | Reference to DISTRIBUTORS. |
| RETAILER_ID | NUMBER | No | Reference to RETAILERS. |
| EFFECTIVE_START_DATE | DATE | No | First date on which the assignment is valid. |
| EFFECTIVE_END_DATE | DATE | No | Last date on which the assignment is valid. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.6 GEOGRAPHY

Geographic reference information for the operating territory.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| GEOGRAPHY_ID | NUMBER | No | Unique geography identifier. |
| CITY | TEXT | No | City or town. |
| DISTRICT | TEXT | No | District. |
| STATE | TEXT | No | State or union territory. |
| REGION | TEXT | No | Business region. |
| COUNTRY | TEXT | No | Country. |
| POSTAL_CODE | TEXT | No | Postal or PIN code. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.7 PACKAGING_TYPES

Product packaging-type reference list.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| PACKAGING_TYPE_ID | NUMBER | No | Unique packaging-type identifier. |
| PACKAGING_TYPE_NAME | TEXT | No | Packaging type name. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.8 PRODUCTS

Product/SKU master with commercial and pack attributes.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| PRODUCT_ID | NUMBER | No | Unique product identifier. |
| SKU | TEXT | No | Stock keeping unit code. |
| PRODUCT_NAME | TEXT | No | Product display name. |
| BRAND_ID | NUMBER | No | Reference to BRANDS. |
| SUBCATEGORY_ID | NUMBER | No | Reference to SUBCATEGORIES; category is derived through this relationship. |
| UOM_ID | NUMBER | No | Reference to UOM for the product selling/stock unit. |
| CONTENT_UOM_ID | NUMBER | No | Reference to UOM for the product content unit. |
| PACKAGING_TYPE_ID | NUMBER | No | Reference to PACKAGING_TYPES. |
| MRP | NUMBER | No | Maximum retail price in INR. |
| STANDARD_COST | NUMBER | No | Reference standard product cost in INR. |
| PACK_SIZE | NUMBER | No | Quantity or content amount represented by one pack. |
| UNITS_PER_CASE | NUMBER | No | Number of individual packs in one case. |
| SHELF_LIFE_DAYS | NUMBER | No | Product shelf life in days. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| BATCH_ID | TEXT | Yes | Generation or ingestion batch identifier. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |

### 1.9 PRODUCT_TAX_RATES

Product-level tax configuration with effective dating.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| TAX_RATE_ID | NUMBER | No | Unique tax-rate record identifier. |
| PRODUCT_ID | NUMBER | No | Reference to PRODUCTS. |
| CATEGORY_ID | NUMBER | No | Reference to CATEGORIES for tax classification. |
| TAX_RATE_PCT | NUMBER | No | Tax rate percentage applicable during the effective period. |
| EFFECTIVE_START_DATE | DATE | No | First date the tax rate applies. |
| EFFECTIVE_END_DATE | DATE | No | Last date the tax rate applies. |
| TAX_SOURCE | TEXT | No | Source or rationale for the tax configuration. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.10 RETAILERS

Retail outlet master information.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| RETAILER_ID | NUMBER | No | Unique retailer identifier. |
| RETAILER_NAME | TEXT | No | Retail outlet name. |
| RETAILER_TYPE | TEXT | No | Retailer classification or type. |
| GEOGRAPHY_ID | NUMBER | No | Reference to GEOGRAPHY. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.11 SALES_CHANNELS

Sales-channel reference information.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| SALES_CHANNEL_ID | NUMBER | No | Unique sales-channel identifier. |
| SALES_CHANNEL_NAME | TEXT | No | Sales channel name. |
| SALES_CHANNEL_DESCRIPTION | TEXT | No | Description of the sales channel. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.12 SUBCATEGORIES

Product subcategories and their parent categories.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| SUBCATEGORY_ID | NUMBER | No | Unique subcategory identifier. |
| CATEGORY_ID | NUMBER | No | Reference to CATEGORIES. |
| SUBCATEGORY_NAME | TEXT | No | Subcategory name. |
| SUBCATEGORY_DESCRIPTION | TEXT | No | Description of the subcategory. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.13 UOM

Units of measure used by product and content quantities.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| UOM_ID | NUMBER | No | Unique unit-of-measure identifier. |
| UOM_CODE | TEXT | No | Short unit code. |
| UOM_NAME | TEXT | No | Unit name. |
| UOM_DESCRIPTION | TEXT | No | Description of the unit. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

### 1.14 WAREHOUSES

Warehouse and storage-location master information. This is a reference dataset only in the current model.

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| WAREHOUSE_ID | NUMBER | No | Unique warehouse identifier. |
| WAREHOUSE_NAME | TEXT | No | Warehouse name. |
| GEOGRAPHY_ID | NUMBER | No | Reference to GEOGRAPHY. |
| SOURCE_FILE | TEXT | Yes | Source file used for ingestion. |
| MASTER_VERSION | TEXT | Yes | Approved master-data version. |
| CREATED_AT | TIMESTAMP_NTZ | Yes | Row creation or ingestion timestamp. |
| UPDATED_AT | TIMESTAMP_NTZ | Yes | Last row update timestamp. |

## 2. Transaction Data Dictionary

The following four datasets are generated by the current transaction workflow: **Orders → Order Items → Invoices → Sales**. The column names below follow the Python generator output contracts. Types are logical recommendations inferred from generated values and must be checked against the deployed RAW/SILVER DDL.

### 2.1 ORDERS

Stores retailer order headers.

**Grain:** One row per retailer order.

| Column | Logical Data Type | Description |
|---|---|---|
| ORDER_ID | VARCHAR | Unique order business identifier. |
| RETAILER_ID | NUMBER | Retailer placing the order; references RETAILERS. |
| DISTRIBUTOR_ID | NUMBER | Distributor receiving the order; references DISTRIBUTORS. |
| SALES_CHANNEL_ID | NUMBER | Sales channel associated with the order; references SALES_CHANNELS. |
| ORDER_DATE | DATE | Date the retailer placed the order. |
| REQUESTED_DELIVERY_DATE | DATE | Date requested by the retailer for delivery. |
| ORDER_STATUS | VARCHAR | Initial order status, such as CONFIRMED or CANCELLED. |
| CREATED_AT | TIMESTAMP_NTZ | Timestamp associated with order creation. |
| UPDATED_AT | TIMESTAMP_NTZ | Last update timestamp emitted by the order generator. |

### 2.2 ORDER_ITEMS

Stores product lines within retailer orders.

**Grain:** One row per product line within an order.

| Column | Logical Data Type | Description |
|---|---|---|
| ORDER_ITEM_ID | VARCHAR | Unique order-item business identifier. |
| ORDER_ID | VARCHAR | Parent order; references ORDERS. |
| PRODUCT_ID | NUMBER | Ordered product; references PRODUCTS. |
| ORDERED_QUANTITY | NUMBER | Quantity requested by the retailer. |
| REQUESTED_UNIT_PRICE | NUMBER | Requested unit price; the invoice generator validates it against product MRP. |
| REQUESTED_DISCOUNT_PCT | NUMBER | Discount percentage requested for the order line. |
| CREATED_AT | TIMESTAMP_NTZ | Order-item creation timestamp. |

### 2.3 INVOICES

Stores invoice headers generated for confirmed orders.

**Grain:** One row per invoice header. An order may have multiple invoice records in a void/replacement scenario.

| Column | Logical Data Type | Description |
|---|---|---|
| INVOICE_ID | VARCHAR | Unique invoice business identifier. |
| ORDER_ID | VARCHAR | Order associated with the invoice; references ORDERS. |
| INVOICE_DATE | DATE | Date the invoice is issued or recorded. |
| PAYMENT_DUE_DATE | DATE | Payment due date based on the configured credit period. |
| INVOICE_STATUS | VARCHAR | Invoice status, including ISSUED or VOID. |
| REPLACES_INVOICE_ID | VARCHAR | Previous invoice identifier replaced by this invoice; blank when not applicable. |
| REPLACED_BY_INVOICE_ID | VARCHAR | Replacement invoice identifier for a void invoice; blank when not applicable. |
| CURRENCY_CODE | VARCHAR | Transaction currency code; INR for this project. |
| SUBTOTAL_AMOUNT | NUMBER | Sum of gross sales amounts for invoice lines. |
| DISCOUNT_AMOUNT | NUMBER | Total discount amount for the invoice. |
| TAXABLE_AMOUNT | NUMBER | Invoice amount after discount and before tax. |
| TAX_AMOUNT | NUMBER | Total tax amount for the invoice. |
| INVOICE_TOTAL | NUMBER | Total invoice amount including tax. |
| CREATED_AT | TIMESTAMP_NTZ | Invoice creation timestamp. |

### 2.4 SALES

Stores invoiced sales product lines.

**Grain:** One row per invoiced order-item line on an invoice. An order item can be represented on more than one invoice line where partial invoicing or replacement scenarios apply.

| Column | Logical Data Type | Description |
|---|---|---|
| SALES_ID | VARCHAR | Unique sales-line business identifier. |
| INVOICE_ID | VARCHAR | Parent invoice; references INVOICES. |
| ORDER_ITEM_ID | VARCHAR | Source order item; references ORDER_ITEMS. |
| PRODUCT_ID | NUMBER | Product sold; references PRODUCTS. |
| INVOICED_QUANTITY | NUMBER | Quantity invoiced on this sales line. |
| UNIT_PRICE | NUMBER | Selling price per unit in INR. |
| UNIT_COST_AT_INVOICE | NUMBER | Product standard cost captured for the invoice line. |
| GROSS_AMOUNT | NUMBER | INVOICED_QUANTITY multiplied by UNIT_PRICE. |
| DISCOUNT_PCT | NUMBER | Discount percentage applied to the line. |
| DISCOUNT_AMOUNT | NUMBER | Monetary discount applied to the line. |
| TAXABLE_AMOUNT | NUMBER | Gross amount less discount; tax calculation base. |
| TAX_RATE_PCT | NUMBER | Tax percentage applied to the line for the invoice date. |
| TAX_AMOUNT | NUMBER | Tax amount calculated for the line. |
| LINE_TOTAL | NUMBER | Taxable amount plus tax amount. |

## 3. Table Relationships

| Parent Dataset | Child Dataset | Relationship | Description |
|---|---|---|---|
| CATEGORIES | SUBCATEGORIES | 1:M | One category can contain multiple subcategories. |
| SUBCATEGORIES | PRODUCTS | 1:M | One subcategory can classify multiple products. |
| BRANDS | PRODUCTS | 1:M | One brand can be associated with multiple products. |
| UOM | PRODUCTS (UOM_ID) | 1:M | One UOM can be used by multiple products as the selling/stock unit. |
| UOM | PRODUCTS (CONTENT_UOM_ID) | 1:M | One UOM can be used by multiple products as the content unit. |
| PACKAGING_TYPES | PRODUCTS | 1:M | One packaging type can be used by multiple products. |
| PRODUCTS | PRODUCT_TAX_RATES | 1:M | A product can have multiple effective-dated tax-rate records. |
| CATEGORIES | PRODUCT_TAX_RATES | 1:M | A category can be referenced by multiple product tax records. |
| GEOGRAPHY | DISTRIBUTORS | 1:M | One geography can be associated with multiple distributors. |
| GEOGRAPHY | RETAILERS | 1:M | One geography can be associated with multiple retailers. |
| GEOGRAPHY | WAREHOUSES | 1:M | One geography can be associated with multiple warehouses. |
| DISTRIBUTORS | DISTRIBUTOR_RETAILER_MAPPINGS | 1:M | One distributor can have multiple retailer assignments over time. |
| RETAILERS | DISTRIBUTOR_RETAILER_MAPPINGS | 1:M | One retailer can have multiple historical distributor assignments. |
| RETAILERS | ORDERS | 1:M | A retailer can place multiple orders. |
| DISTRIBUTORS | ORDERS | 1:M | A distributor can receive multiple orders. |
| SALES_CHANNELS | ORDERS | 1:M | A sales channel can be associated with multiple orders. |
| ORDERS | ORDER_ITEMS | 1:M | One order can contain multiple product lines. |
| ORDERS | INVOICES | 1:M | An order can have invoice records, including void/replacement scenarios. |
| ORDER_ITEMS | SALES | 1:0..M | An order item can be represented by one or more invoiced sales lines. |
| INVOICES | SALES | 1:M | One invoice contains one or more sales lines. |
| PRODUCTS | ORDER_ITEMS | 1:M | One product can appear in multiple order items. |
| PRODUCTS | SALES | 1:M | One product can appear in multiple sales lines. |
| DATES | ORDERS | Reference | ORDER_DATE and REQUESTED_DELIVERY_DATE can be conformed to FULL_DATE for calendar reporting. |
| DATES | INVOICES | Reference | INVOICE_DATE and PAYMENT_DUE_DATE can be conformed to FULL_DATE for calendar reporting. |

**Effective-dated assignment rule:** The distributor selected on an order must have a valid distributor-retailer mapping for that retailer on the ORDER_DATE. The effective period is inclusive of EFFECTIVE_START_DATE and EFFECTIVE_END_DATE.

## 4. Relationship Diagram

The ER diagram below contains only the 14 current master datasets and four current transaction datasets. Inventory and shipment entities are intentionally excluded.

```mermaid
erDiagram
    CATEGORIES ||--o{ SUBCATEGORIES : contains
    SUBCATEGORIES ||--o{ PRODUCTS : classifies
    BRANDS ||--o{ PRODUCTS : brands
    UOM ||--o{ PRODUCTS : selling_uom
    UOM ||--o{ PRODUCTS : content_uom
    PACKAGING_TYPES ||--o{ PRODUCTS : packages

    PRODUCTS ||--o{ PRODUCT_TAX_RATES : has_rates
    CATEGORIES ||--o{ PRODUCT_TAX_RATES : tax_classifies

    GEOGRAPHY ||--o{ DISTRIBUTORS : locates
    GEOGRAPHY ||--o{ RETAILERS : locates
    GEOGRAPHY ||--o{ WAREHOUSES : locates

    DISTRIBUTORS ||--o{ DISTRIBUTOR_RETAILER_MAPPINGS : assigned
    RETAILERS ||--o{ DISTRIBUTOR_RETAILER_MAPPINGS : mapped

    RETAILERS ||--o{ ORDERS : places
    DISTRIBUTORS ||--o{ ORDERS : receives
    SALES_CHANNELS ||--o{ ORDERS : classifies

    ORDERS ||--|{ ORDER_ITEMS : contains
    ORDERS ||--o{ INVOICES : billed_by
    ORDER_ITEMS ||--o{ SALES : invoiced_as
    INVOICES ||--|{ SALES : contains

    PRODUCTS ||--o{ ORDER_ITEMS : ordered_product
    PRODUCTS ||--o{ SALES : sold_product

    DATES ||--o{ ORDERS : order_and_delivery_dates
    DATES ||--o{ INVOICES : invoice_and_due_dates
```

## 5. Business Rules and Financial Calculations

### 5.1 Order and Mapping Rules

- Each ORDER_ID identifies one order header.
- Each ORDER_ITEM_ID identifies one order line.
- An order can contain multiple product lines.
- ORDERED_QUANTITY must be greater than zero.
- Confirmed orders must contain at least one order item.
- Cancelled orders are excluded from invoice generation.
- The distributor-retailer mapping must be valid on the order date.

### 5.2 Invoice and Sales Rules

- Invoices are generated for confirmed orders.
- An order can have multiple invoice records in void/replacement scenarios.
- A VOID invoice is linked to its replacement through REPLACED_BY_INVOICE_ID.
- The replacement invoice identifies the previous invoice through REPLACES_INVOICE_ID.
- Invoice header amounts are aggregated from associated sales lines.

### 5.3 Tax and Financial Rules

- PRODUCT_TAX_RATES is master/reference data.
- Exactly one tax rate must be effective for a PRODUCT_ID on the INVOICE_DATE.
- SALES.TAX_RATE_PCT stores the rate actually applied to the sales line.
- SALES.TAX_AMOUNT stores the calculated amount. Historical reporting should use the applied transaction rate and amount, not the current master rate.

| Calculation | Formula |
|---|---|
| Gross amount | INVOICED_QUANTITY × UNIT_PRICE |
| Discount amount | GROSS_AMOUNT × DISCOUNT_PCT / 100 |
| Taxable amount | GROSS_AMOUNT − DISCOUNT_AMOUNT |
| Tax amount | TAXABLE_AMOUNT × TAX_RATE_PCT / 100 |
| Line total | TAXABLE_AMOUNT + TAX_AMOUNT |
| Invoice subtotal | Sum of GROSS_AMOUNT for invoice sales lines |
| Invoice total | Sum of LINE_TOTAL for invoice sales lines |

VOID invoices should be excluded from recognized revenue according to the project's accounting rule.

## 6. Data Quality and Operational Metadata

Master datasets include SOURCE_FILE and MASTER_VERSION lineage fields; some also include BATCH_ID. CREATED_AT and UPDATED_AT support operational traceability.

The project also maintains master validation and release-control objects. These are technical governance objects, not additional business master datasets.

| Governance Object | Purpose |
|---|---|
| MASTER_DQ_CONFIG | Configuration of master-data quality checks. |
| MASTER_FK_CONFIG | Configuration of cross-master referential-integrity checks. |
| MASTER_RELEASE_AUDIT | Audit record for master release decisions. |
| MASTER_RELEASE_SNAPSHOT | Snapshot of master tables and versions associated with a release. |

## 7. Scope Summary

| Dataset / Table | Classification | Purpose |
|---|---|---|
| BRANDS | Master | Brand reference information. |
| CATEGORIES | Master | Top-level FMCG product categories. |
| DATES | Master | Calendar and fiscal date reference data. |
| DISTRIBUTORS | Master | Distributor business entities. |
| DISTRIBUTOR_RETAILER_MAPPINGS | Master / Mapping | Effective-dated retailer-to-distributor assignments. |
| GEOGRAPHY | Master | Geographic reference hierarchy. |
| PACKAGING_TYPES | Master | Product packaging-type reference data. |
| PRODUCTS | Master | Product/SKU master and commercial attributes. |
| PRODUCT_TAX_RATES | Master / Configuration | Effective-dated product tax rates. |
| RETAILERS | Master | Retail outlet information. |
| SALES_CHANNELS | Master | Sales-channel reference data. |
| SUBCATEGORIES | Master | Product subcategories and parent categories. |
| UOM | Master | Units of measure. |
| WAREHOUSES | Master | Warehouse reference information only. |
| ORDERS | Transaction | Retailer order headers. |
| ORDER_ITEMS | Transaction | Product lines within retailer orders. |
| INVOICES | Transaction | Invoice headers and invoice totals. |
| SALES | Transaction | Invoiced sales lines and financial measures. |

