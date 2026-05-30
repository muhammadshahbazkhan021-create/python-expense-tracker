"""
Expense Tracker - Shop Receipt Style
=====================================
- Single file: expenses.csv
- One row per customer visit
- Subtotal + Running Total + Final Bill
"""

import csv
import os
import shutil
from datetime import datetime
from collections import defaultdict

# ─────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────
CSV_FILE      = "expenses.csv"
CUSTOMER_NAME = "XYZ"
FIELDNAMES    = ["id", "date", "customer", "items_summary", "grand_total"]

# ─────────────────────────────────────────
#  CATALOG
# ─────────────────────────────────────────
CATALOG = {
    "🍔 Food": [
        ("Biryani",          250.0), ("Burger",           80.0),
        ("Pizza",            350.0), ("Sandwich",          60.0),
        ("Chai",              20.0), ("Paratha",           30.0),
        ("Nihari",           180.0), ("Pulao",            200.0),
        ("Samosa",            15.0), ("Cold Drink",        40.0),
    ],
    "🚗 Transport": [
        ("Petrol (1 Ltr)",   280.0), ("Uber Ride",        150.0),
        ("Careem Ride",      130.0), ("Bus Ticket",        30.0),
        ("Train Ticket",     200.0), ("Rickshaw",          50.0),
        ("Car Wash",         200.0), ("Parking Fee",       50.0),
        ("Oil Change",       800.0), ("Tyre Puncture",    100.0),
    ],
    "🏠 Housing": [
        ("Monthly Rent",   25000.0), ("Electricity Bill", 3000.0),
        ("Gas Bill",        1500.0), ("Internet Bill",   1200.0),
        ("Water Bill",       500.0), ("Plumber Fee",     1000.0),
        ("Painter Fee",     5000.0), ("Cleaning Items",   400.0),
        ("Light Bulb",       150.0), ("Fan Repair",       600.0),
    ],
    "💊 Health": [
        ("Doctor Visit",     500.0), ("Panadol",           50.0),
        ("Disprin",           30.0), ("Gym Monthly",     2000.0),
        ("Blood Test",       800.0), ("Eye Test",         600.0),
        ("Dental Checkup",  1000.0), ("Vitamins",         400.0),
        ("Cough Syrup",      120.0), ("Bandage Pack",      80.0),
    ],
    "🛍️ Shopping": [
        ("T-Shirt",          800.0), ("Jeans",           2000.0),
        ("Shoes",           3500.0), ("Watch",           5000.0),
        ("Laptop Bag",      1500.0), ("Phone Cover",      300.0),
        ("Headphones",      2500.0), ("Stationery Set",   200.0),
        ("Backpack",        1800.0), ("Sunglasses",      1200.0),
    ],
}

CATEGORIES = list(CATALOG.keys())


# ─────────────────────────────────────────
#  DATA LAYER  —  sirf ek CSV_FILE
# ─────────────────────────────────────────
def backup_csv(file_path, backup_path):
    """Copy file to backup_path then delete original (Windows-safe)."""
    if os.path.exists(file_path):
        shutil.copy2(file_path, backup_path)
        os.remove(file_path)


def load_records() -> list:
    """Load all records from expenses.csv. Returns empty list if file not found."""
    if not os.path.exists(CSV_FILE):
        return []

    # Read fieldnames first (file closed before backup)
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        if not fieldnames or "grand_total" not in fieldnames:
            pass  # handle below after file is closed
        else:
            rows = []
            for r in reader:
                r["grand_total"] = float(r["grand_total"])
                rows.append(r)
            return rows

    # Old format — file is now closed, safe to backup on Windows
    backup = CSV_FILE.replace(".csv", "_backup.csv")
    backup_csv(CSV_FILE, backup)
    print(f"\n  ⚠️  Old CSV format found — backup saved: {backup}\n")
    return []


def save_records(records: list) -> None:
    """Save all records to expenses.csv (overwrites each time)."""
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(records)


def next_id(records: list) -> str:
    if not records:
        return "1"
    return str(max(int(r["id"]) for r in records) + 1)


# ─────────────────────────────────────────
#  DISPLAY HELPERS
# ─────────────────────────────────────────
W = 54

def clr():
    os.system("cls" if os.name == "nt" else "clear")

def brow(text, align="left"):
    inner = W - 4
    s = text.center(inner) if align == "center" else text.ljust(inner)
    return f"  │ {s} │"

def btop():  print(f"  ╔{'═'*(W-2)}╗")
def bbot():  print(f"  ╚{'═'*(W-2)}╝")
def bdiv():  print(f"  ╠{'═'*(W-2)}╣")
def bsep():  print(f"  ├{'─'*(W-2)}┤")
def bline(): print(f"  │{'─'*(W-2)}│")


def print_bill(customer, date, cart):
    """Subtotal + Running Total + Grand Total receipt."""
    clr()
    btop()
    print(brow("💰  EXPENSE  TRACKER", "center"))
    print(brow("━━━━  FINAL BILL  ━━━━", "center"))
    bdiv()
    print(brow(f" Customer  :  {customer}"))
    print(brow(f" Date      :  {date}"))
    bsep()
    print(brow(f"  {'Item':<20} {'Qty':>4}  {'Price':>7}  {'Subtotal':>8}"))
    bline()

    running = 0.0
    for (_, item, price, qty) in cart:
        subtotal  = price * qty
        running  += subtotal
        print(brow(f"  {item:<20} {qty:>4}  {price:>7,.0f}  {subtotal:>8,.0f}"))
        print(brow(f"  {'':20}       {'Running →':>7}  {running:>8,.0f}"))
        bline()

    bdiv()
    print(brow(f"  {'GRAND TOTAL':<35}  {running:>8,.0f}"))
    bbot()
    print()
    return running


MENU = """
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
"""


# ─────────────────────────────────────────
#  ADD EXPENSE
# ─────────────────────────────────────────
def add_expense(records: list) -> None:
    cart = []
    date = datetime.today().strftime("%Y-%m-%d")

    while True:

        # Cart preview ─────────────────────
        if cart:
            btop()
            print(brow("🛒  Cart Summary", "center"))
            bsep()
            running = 0.0
            for (_, n, p, q) in cart:
                sub = p * q; running += sub
                print(brow(f"  {n:<24}  x{q}  =  Rs.{sub:>7,.0f}"))
            bsep()
            print(brow(f"  {'Running Total':<28}  Rs.{running:>7,.0f}"))
            bbot()
            print()

        # Category select ──────────────────
        btop()
        print(brow("➕  Select a Category", "center"))
        bdiv()
        for i, cat in enumerate(CATEGORIES, 1):
            print(brow(f"   {i}.  {cat}"))
        bbot()

        ch = input("\n  Select category number (q = done, print bill): ").strip().lower()

        if ch == "q":
            if not cart:
                print("\n  ✗ No items added yet.")
                input("  Enter..."); return
            break   # ← final bill pe jao

        if not (ch.isdigit() and 1 <= int(ch) <= len(CATEGORIES)):
            print("  ✗ Invalid number, try again."); input("  Enter..."); continue

        cat   = CATEGORIES[int(ch) - 1]
        items = CATALOG[cat]

        # Items select ─────────────────────
        while True:
            if cart:
                btop()
                print(brow("🛒  Cart Summary", "center"))
                bsep()
                rt = 0.0
                for (_, n, p, q) in cart:
                    sub = p * q; rt += sub
                    print(brow(f"  {n:<24}  x{q}  =  Rs.{sub:>7,.0f}"))
                bsep()
                print(brow(f"  {'Running Total':<28}  Rs.{rt:>7,.0f}"))
                bbot()
                print()

            btop()
            print(brow(f"  {cat}  — Select an Item", "center"))
            bdiv()
            for i, (name, price) in enumerate(items, 1):
                print(brow(f"  {i:>2}.  {name:<26}  Rs.{price:>7,.0f}"))
            bbot()

            ich = input("\n  Select item number (b = back to categories): ").strip().lower()
            if ich == "b":
                break

            if not (ich.isdigit() and 1 <= int(ich) <= len(items)):
                print("  ✗ Invalid number, try again."); input("  Enter..."); continue

            item_name, item_price = items[int(ich) - 1]

            # Quantity ─────────────────────
            while True:
                try:
                    qty = int(input(f"\n  Enter quantity for '{item_name}': ").strip())
                    if qty <= 0: raise ValueError
                    break
                except ValueError:
                    print("  ✗ Please enter a valid quantity (1 or more).")

            cart.append((cat, item_name, item_price, qty))
            subtotal = item_price * qty

            # Subtotal card ────────────────
            btop()
            print(brow("  ✅  Item Added!", "center"))
            bdiv()
            print(brow(f"  Item      :  {item_name}"))
            print(brow(f"  Qty       :  {qty}"))
            print(brow(f"  Price     :  Rs. {item_price:,.0f}"))
            print(brow(f"  Subtotal  :  Rs. {subtotal:,.0f}"))
            bdiv()
            running_now = sum(p * q for (_, _, p, q) in cart)
            print(brow(f"  Running Total  →  Rs. {running_now:,.0f}"))
            bbot()
            print()

            more = input("  Add another item? (y = yes / n = print bill): ").strip().lower()
            if more != "y":
                # Final bill + CSV save ────
                grand = print_bill(CUSTOMER_NAME, date, cart)

                summary = " | ".join(f"{n} x{q} @{p:.0f}" for (_, n, p, q) in cart)
                records.append({
                    "id":            next_id(records),
                    "date":          date,
                    "customer":      CUSTOMER_NAME,
                    "items_summary": summary,
                    "grand_total":   grand,
                })
                save_records(records)   # ← sirf expenses.csv mein save

                print(f"  💾  Record #{records[-1]['id']} — expenses.csv mein save ho gaya.")
                input("\n  Press Enter to go back to menu...")
                return


# ─────────────────────────────────────────
#  VIEW RECORDS
# ─────────────────────────────────────────
def view_records(records: list) -> None:
    if not records:
        print("\n  No records found."); input("  Enter..."); return

    print(f"\n  {'ID':>4}  {'Date':<12} {'Customer':<10} {'Grand Total':>12}  Items")
    print("  " + "─" * 80)
    for r in records:
        short = r["items_summary"][:44] + "..." if len(r["items_summary"]) > 44 else r["items_summary"]
        print(f"  [{r['id']:>3}]  {r['date']:<12} {r['customer']:<10} "
              f"Rs.{r['grand_total']:>9,.0f}   {short}")
    print("  " + "─" * 80)
    total_all = sum(r["grand_total"] for r in records)
    print(f"  {'ALL TIME TOTAL':>40}  Rs.{total_all:>9,.0f}\n")
    input("  Press Enter to continue...")


# ─────────────────────────────────────────
#  DELETE
# ─────────────────────────────────────────
def delete_record(records: list) -> None:
    view_records(records)
    rid = input("  Enter ID to delete (q = cancel): ").strip()
    if rid.lower() == "q": return
    before = len(records)
    records[:] = [r for r in records if r["id"] != rid]
    if len(records) < before:
        save_records(records)
        print(f"  ✓ ID #{rid} deleted successfully.")
    else:
        print(f"  ✗ ID {rid} not found.")
    input("  Enter...")


# ─────────────────────────────────────────
#  MONTHLY SUMMARY
# ─────────────────────────────────────────
def monthly_summary(records: list) -> None:
    if not records:
        print("\n  No data available."); input("  Enter..."); return

    by_month = defaultdict(list)
    for r in records:
        by_month[r["date"][:7]].append(r)

    for month in sorted(by_month.keys(), reverse=True):
        items = by_month[month]
        total = sum(r["grand_total"] for r in items)
        label = datetime.strptime(month, "%Y-%m").strftime("%B %Y")
        print(f"\n  ┌─ {label}  ──  Rs. {total:,.0f}  ({len(items)} visits)")
        for r in items:
            short = r["items_summary"][:42]
            print(f"  │  [{r['id']:>3}]  Rs.{r['grand_total']:>8,.0f}  —  {short}")
        print(f"  └{'─'*58}")

    input("\n  Press Enter to continue...")


# ─────────────────────────────────────────
#  QUICK STATS
# ─────────────────────────────────────────
def quick_stats(records: list) -> None:
    if not records:
        print("\n  No data available."); input("  Enter..."); return

    grand = sum(r["grand_total"] for r in records)
    avg   = grand / len(records)
    top   = max(records, key=lambda r: r["grand_total"])

    print(f"\n  Total Spend    :  Rs. {grand:,.0f}")
    print(f"  Total Visits   :  {len(records)}")
    print(f"  Avg per Visit  :  Rs. {avg:,.0f}")
    print(f"  Highest Bill   :  Rs. {top['grand_total']:,.0f}  "
          f"(ID #{top['id']} — {top['date']})")
    print(f"\n  CSV File       :  {os.path.abspath(CSV_FILE)}")
    input("\n  Press Enter to continue...")




# ─────────────────────────────────────────
#  EXPORT CSV
# ─────────────────────────────────────────
def export_csv(records: list) -> None:
    if not records:
        print("\n  No data available to export.")
        input("  Enter..."); return

    print("\n  What do you want to export?")
    print("  1.  All records")
    print("  2.  Specific month only")
    ch = input("\n  Choice: ").strip()

    to_export = records

    if ch == "2":
        # Month list dikho
        months = sorted(set(r["date"][:7] for r in records), reverse=True)
        print()
        for i, m in enumerate(months, 1):
            label = datetime.strptime(m, "%Y-%m").strftime("%B %Y")
            count = sum(1 for r in records if r["date"][:7] == m)
            print(f"  {i}.  {label}  ({count} records)")
        mc = input("\n  Select month number: ").strip()
        if mc.isdigit() and 1 <= int(mc) <= len(months):
            selected = months[int(mc) - 1]
            to_export = [r for r in records if r["date"][:7] == selected]
            default_name = f"expenses_{selected}"
        else:
            print("  ✗ Invalid choice."); input("  Enter..."); return
    else:
        default_name = "expenses_export"

    fname = input(f"\n  Enter file name [{default_name}]: ").strip()
    if not fname:
        fname = default_name
    if not fname.endswith(".csv"):
        fname += ".csv"

    # Galat naam check — sirf valid characters
    fname = fname.replace(" ", "_")

    with open(fname, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(to_export)

    total = sum(r["grand_total"] for r in to_export)
    print(f"\n  ✅  Export complete!")
    print(f"  📄  File    : {os.path.abspath(fname)}")
    print(f"  📝  Records : {len(to_export)}")
    print(f"  💰  Total   : Rs. {total:,.0f}")
    input("\n  Press Enter to continue...")

# ─────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────
def main():
    records = load_records()
    while True:
        print(MENU)
        print(f"  📂 File  : {CSV_FILE}")
        print(f"  📝 Total records: {len(records)}")
        ch = input("\n  Your choice: ").strip()

        if   ch == "1": add_expense(records)
        elif ch == "2": view_records(records)
        elif ch == "3": delete_record(records)
        elif ch == "4": monthly_summary(records)
        elif ch == "5": quick_stats(records)
        elif ch == "6": export_csv(records)
        elif ch == "7": clr(); print("\n  Khuda Hafiz! 👋\n"); break
        else: print("  ✗ Please choose between 1–7."); input("  Enter...")


if __name__ == "__main__":
    main()