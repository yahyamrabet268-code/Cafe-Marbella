# Café Marbella — Data Analysis Case Study

A end-to-end data analysis project investigating why a downtown café's
customer traffic and revenue declined sharply over a 6-month period. Built
as a portfolio case study demonstrating the full analyst workflow: raw data
ingestion → cleaning → exploratory data analysis → findings report.

## The Scenario

Café Marbella sells hot/cold coffee & tea, fast food (pizza, sandwiches,
burgers), and desserts. The owner noticed the café "feels less busy" and
asked for a root-cause investigation using the last 6 months of raw POS
(cashier machine) exports.

## What This Project Does

1. **Ingests** a raw, messy POS export (`data/cafe_pos_data.csv`) —
   inconsistent formatting, typos, missing values, duplicate rows, mixed
   date formats, and price entry errors, as you'd expect from a real
   cashier system.
2. **Cleans** every column through a modular pipeline (`src/cleaning.py`,
   `src/prices_cleaning.py`).
3. **Analyzes** the cleaned data through an interactive menu
   (`src/eda.py`) — traffic trends, category/item performance, basket
   size, refund rates, channel shifts, and more, all comparing "before"
   vs. "after" a key trigger date.
4. **Outputs** results to the terminal and saves them as Markdown files
   in `outputs/` for easy reference or inclusion in a final report.

## Project Structure

```
Cafe Marbella/
├── data/
│   └── cafe_pos_data.csv        # raw POS export (input)
├── outputs/                     # generated reports (created on run)
├── src/
│   ├── ingestion.py              # load_data()
│   ├── cleaning.py               # column-level cleaning functions
│   ├── prices_cleaning.py        # unit_price cleaning pipeline
│   └── eda.py                    # analysis + reporting functions
├── main.py                       # menu-driven entry point
├── requirements.txt
├── Makefile
└── README.md
```

## How It Works

### 1. Ingestion
`src/ingestion.py` loads the raw CSV into a DataFrame.

### 2. Cleaning (`src/cleaning.py`, `src/prices_cleaning.py`)
Each function targets one column and returns a cleaned `DataFrame`:

| Function | Fixes |
|---|---|
| `clean_dates` | Parses mixed `YYYY-MM-DD` / `DD/MM/YYYY` formats into proper datetimes |
| `clean_order_type` | Standardizes typos/casing (`Dinein` → `Dine-in`), fills missing as `Unknown` |
| `clean_item_name` | Fixes casing, whitespace, and misspellings (`Capuccino` → `Cappuccino`) |
| `clean_category` | Standardizes formatting, fills missing values via item-name lookup |
| `clean_quantity` | Flags refunds (`is_refund`) and adds an absolute-value column (`quantity_abs`) |
| `clean_payment_method` | Standardizes casing/wording (`MobilePay` → `Mobile Payment`) |
| `clean_unit_price` | Fills missing prices and corrects misinput outliers, using a per-item/per-period lookup |
| `clean_total_price` | Recalculates `total_price` from `quantity × unit_price`, flags mismatches |
| `clean_transaction_id` | Validates and normalizes ID formatting |

`main.py` also drops exact duplicate rows after cleaning (while preserving
legitimate repeated line items, like the same drink ordered twice on one
receipt).

### 3. Analysis (`src/eda.py`)
All analysis functions follow a consistent "before vs. after a split date"
pattern to measure the impact of a key event (default: `2026-04-15`,
the date the investigation identified as the turning point). Functions
cover: daily trends, category/item performance, basket size, refund rate,
hourly/weekday patterns, order-type (dine-in/takeaway/delivery) shift,
revenue by category, average transaction value, payment method trend, and
weekend vs. weekday revenue.

### 4. Reporting
Every analysis result can be printed to the terminal **and** saved as a
`.md` file in `outputs/` via `save_output()`, so findings can be reviewed
later or dropped straight into a written report.

## Running the Project

```bash
make run
```

The first run creates a virtual environment and installs dependencies
from `requirements.txt`. Subsequent runs skip straight to launching the
program. You'll be shown a menu:

```
Café Marbella — Analysis Menu
------------------------------
1. Full report
2. Daily transactions (plot)
3. Category change (before/after)
4. Daily revenue (plot)
5. Rolling 7-day transaction trend (plot)
6. Basket size (before/after)
7. Refund rate (before/after)
8. Hourly trend (before/after)
9. Weekday trend (before/after)
10. Order type shift (before/after)
11. Items (before/after)
12. Revenue by category (before/after)
13. Avg transaction value (before/after)
14. Payment method trend (before/after)
15. Weekend vs weekday revenue
0. Exit
------------------------------
```

Enter a number to run that analysis. Results print to the terminal and
save to `outputs/`.

## Key Finding

Traffic and revenue dropped ~27% starting **April 15, 2026** and never
recovered. The cause isn't fully explained by the price increase applied
to hot drinks that day — food and dessert items, whose prices never
changed, dropped by a similar amount. The evidence points to a combination
of the price hike and a broader decline in the in-café experience (rising
refund/void rate, a shift from dine-in toward delivery), rather than
pricing alone. Full details in `Cafe_Marbella_Findings_Report.md`.

## Tech Stack

- Python, Pandas — cleaning & analysis
- Matplotlib — visualizations
- Makefile — environment setup & automation

## Next Steps

- Rebuild key visuals as an interactive Power BI dashboard using the
  cleaned dataset.
