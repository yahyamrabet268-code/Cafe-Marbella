# Café Marbella — Project Brief

## Background
Café Marbella is a mid-sized café located on a busy downtown street. It has
been open for a few years and built a loyal local following. The menu spans:

- **Hot Coffee**: Espresso, Americano, Cappuccino, Latte, Mocha, Macchiato
- **Hot Tea**: Black Tea, Green Tea, Mint Tea, Chai Latte
- **Cold Beverages**: Iced Coffee, Iced Latte, Lemonade, Fresh Orange Juice, Smoothie, Soda
- **Fast Food**: Pizza slices (Margherita, Pepperoni), sandwiches, burgers, fries, wraps
- **Desserts**: Croissant, Muffin, Cheesecake, Chocolate Cake, Cookie

Customers can dine in, take away, or order delivery.

## The Problem
Over the last several months, the owner has noticed the café "feels less
busy" than it used to. Revenue and foot traffic seem to be trending in the
wrong direction, but the owner doesn't have a clear picture of **when** the
decline started, **which parts of the business** are most affected, or
**why** it's happening.

## What You've Been Given
The owner exported the last 6 months of transaction data directly from the
cashier/POS system: `cafe_pos_data.csv`. This is a raw export — nobody has
cleaned or reviewed it yet, so expect the usual issues you'd find in a real
POS dump (inconsistent formatting, some missing fields, occasional
duplicate entries, typos, etc.).

## Data Dictionary

| Column | Description |
|---|---|
| `transaction_id` | Receipt/order ID. Multiple rows can share the same ID (one row per item on that receipt). |
| `date` | Date of the transaction. |
| `time` | Time of the transaction (24h). |
| `order_type` | Dine-in, Takeaway, or Delivery. |
| `item_name` | Name of the menu item sold. |
| `category` | Product category. |
| `quantity` | Units sold. A negative value indicates a refund/void. |
| `unit_price` | Price per unit (MAD) at the time of sale. |
| `total_price` | quantity × unit_price (as recorded by the till). |
| `payment_method` | Cash, Card, or Mobile Payment. |

## Your Task
As the data analyst, the owner has asked you to:
1. Clean and prepare the data for analysis.
2. Investigate what's really going on — is it fewer customers, smaller
   orders, a specific product/category, a specific time period, or something
   else?
3. Identify the most likely drivers of the decline.
4. Recommend concrete, practical actions the owner could take.

No further context has been provided beyond this brief and the raw export —
part of the exercise is figuring out what questions to ask the data.
