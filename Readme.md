# 💰 Expense Tracker — Python CLI App

A terminal-based expense tracker with shop receipt style billing,
subtotals, running totals, and CSV export.

---

## 📁 Project Structure

```
Expense-Tracker-App/
│
├── expense_tracker.py     # Main Python script
├── expenses.csv           # Auto-generated after first use
└── README.md              # This file
```

---

## ▶️ How to Run

```bash
python expense_tracker.py
```

> Python version should be 3.10 

---

## 🖥️ Main Menu


╔══════════════════════════════════════╗
║       💰  EXPENSE  TRACKER  💰       ║
╠══════════════════════════════════════╣
║   1.  ➕  Add expense               ║
║   2.  📋  View all records          ║
║   3.  🗑️   Delete record            ║
║   4.  📊  Monthly summary           ║
║   5.  📈  Quick stats               ║
║   6.  💾  Export CSV                ║
║   7.  🚪  Quit                      ║
╚══════════════════════════════════════╝
---

## 🔄 Add Expense — Pura Flow

```
1. Choose a category
     ↓
2. 10 items of that category are displayed
     ↓
3. Select an item + enter quantity
     ↓
4. Subtotal + running total is shown
     ↓
5. “Any other item?” → YES → go back to items
             → NO → print final bill
     ↓
6. One row is automatically saved in a CSV file

```

---

## 🧾 Sample Receipt Output

```
╔══════════════════════════════════════════════╗
│           💰  EXPENSE  TRACKER               │
│          ━━━━  FINAL BILL  ━━━━              │
╠══════════════════════════════════════════════╣
│  Customer  :  XYZ                            │
│  Date      :  2025-05-30                     │
├──────────────────────────────────────────────┤
│  Item                Qty   Price   Subtotal  │
│──────────────────────────────────────────────│
│  Biryani               2     250       500   │
│                          Running →     500   │
│──────────────────────────────────────────────│
│  T-Shirt               1     800       800   │
│                          Running →   1,300   │
│──────────────────────────────────────────────│
│  Uber Ride             3     150       450   │
│                          Running →   1,750   │
│──────────────────────────────────────────────│
╠══════════════════════════════════════════════╣
│  GRAND TOTAL                         1,750   │
╚══════════════════════════════════════════════╝
```

---

## 🗂️ Categories & Items

| # | Category       | Items (10 each)                                      |
|---|----------------|------------------------------------------------------|
| 1 | 🍔 Food        | Biryani, Burger, Pizza, Sandwich, Chai, Paratha ...  |
| 2 | 🚗 Transport   | Petrol, Uber, Careem, Bus Ticket, Train Ticket ...   |
| 3 | 🏠 Housing     | Rent, Electricity, Gas, Internet, Water Bill ...     |
| 4 | 💊 Health      | Doctor Visit, Panadol, Gym, Blood Test, Vitamins ... |
| 5 | 🛍️ Shopping    | T-Shirt, Jeans, Shoes, Watch, Headphones ...         |

---

## 💾 CSV Format

Har customer visit ki **ek row** save hoti hai:

```
id, date, customer, items_summary, grand_total
1, 2025-05-30, XYZ, "Biryani x2 @250 | T-Shirt x1 @800", 1300.0
```

| Column         | Description                        |
|----------------|------------------------------------|
| `id`           | Auto-increment ID                  |
| `date`         | Auto — aaj ki date                 |
| `customer`     | Customer name (default: XYZ)       |
| `items_summary`| Saare items ek column mein         |
| `grand_total`  | Poora bill total                   |

---

## ⚙️ Configuration

`expense_tracker.py` you can change this:

```python
CSV_FILE      = "expenses.csv"   # CSV file  name/path
CUSTOMER_NAME = "XYZ"            # Default customer name
```

---

## 📦 Requirements

- Python **3.10+**
- Np external library used
  - `csv`
  - `os`
  - `datetime`
  - `collections`

---

## 🛠️ Features

* ✅ Category-wise item selection (5 categories × 10 items)
* ✅ Subtotal after each item
* ✅ Live running total update
* ✅ Final bill printed in receipt format
* ✅ One customer = one CSV row
* ✅ Automatic date (manual override also possible)
* ✅ Monthly summary with bar chart
* ✅ Quick statistics (total spending, highest bill)
* ✅ Export to a custom CSV file
* ✅ Old CSV files are automatically backed up
`

## 👨‍💻 Made With

- Language : Python 3
- Style    : Intermediate CLI / Terminal App
- Storage  : CSV (no database needed)

---