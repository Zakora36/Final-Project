#==========================
# Months module
#==========================
# Keeps each month's transactions in its own file so months never mix.
#   transactions.csv            -> the CURRENT month only (loaded at startup)
#   transactions_YYYY-MM.csv    -> one archived file per finished month
#   current_month.txt           -> remembers the label of the current month
import glob
import save_update_functions as save_fn

CURRENT_MONTH_FILE = "current_month.txt"   # stores the current month label, like 2026-11
HEADER = "Case Number,Date,Hours,Description,Amount\n"


# ---- Helpers ----
def valid_month_label(label):
    """Return True if label looks like YYYY-MM (for example 2026-12)."""
    if len(label) != 7 or label[4] != "-":
        return False
    year = label[:4]
    month = label[5:]
    if not (year.isdigit() and month.isdigit()):
        return False
    return 1 <= int(month) <= 12


def archive_filename(label):
    return "transactions_" + label + ".csv"


def get_current_month():
    """Return the current month label, or an empty string if none is set yet."""
    try:
        with open(CURRENT_MONTH_FILE, "r") as file:
            return file.read().strip()
    except FileNotFoundError:
        return ""


def set_current_month(label):
    with open(CURRENT_MONTH_FILE, "w") as file:
        file.write(label)


def write_transactions_file(filename, transaction_list):
    """Write any list of transactions to any csv file."""
    with open(filename, "w") as file:
        file.write(HEADER)
        for t in transaction_list:
            line = (
                t["Case Number"] + "," +
                t["Date"] + "," +
                str(t["Hours"]) + "," +
                t["Description"] + "," +
                str(t["Amount"]) + "\n"
            )
            file.write(line)


def read_month_file(label):
    """Read one archived month into a NEW list. Does not touch the current month.
    The saved Amount is used as-is, so later rate changes don't rewrite history."""
    month_transactions = []
    try:
        with open(archive_filename(label), "r") as file:
            next(file)  # skip header
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                case_number, date, hours, description, amount = line.split(",")
                month_transactions.append({
                    "Case Number": case_number,
                    "Date": date,
                    "Hours": float(hours),
                    "Description": description,
                    "Amount": float(amount)
                })
    except FileNotFoundError:
        return None
    return month_transactions


def list_archived_months():
    """Return a sorted list of month labels that have been archived."""
    labels = []
    for filename in glob.glob("transactions_*.csv"):
        label = filename[len("transactions_"):-len(".csv")]
        if valid_month_label(label):
            labels.append(label)
    labels.sort()
    return labels


def previous_month_revenues():
    """Return a dictionary like {"2026-10": 41250.0, ...} for every archived month."""
    revenues = {}
    for label in list_archived_months():
        month_transactions = read_month_file(label)
        total = 0
        for t in month_transactions:
            total += t["Amount"]
        revenues[label] = total
    return revenues


# ---- Menu option 7: Start New Month ----
def start_new_month():
    current = get_current_month()

    # First time ever: find out which month the existing data belongs to
    if current == "":
        current = input("What month is the current data for? (YYYY-MM): ").strip()
        if not valid_month_label(current):
            print("Error: Please use the format YYYY-MM, like 2026-11.")
            return

    new_label = input("Enter the NEW month to start (YYYY-MM): ").strip()

    if not valid_month_label(new_label):
        print("Error: Please use the format YYYY-MM, like 2026-12.")
        return
    if new_label == current:
        print("Error: That is already the current month.")
        return
    if new_label in list_archived_months():
        print("Error: " + new_label + " has already been archived. Use option 8 to view it.")
        return

    confirm = input("Archive " + current + " and start " + new_label + "? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("New month cancelled.")
        return

    # 1. Save the finished month into its own file
    write_transactions_file(archive_filename(current), save_fn.transactions)

    # 2. Empty the live list. .clear() keeps the same list object that the
    #    other modules use, so everything stays in sync.
    save_fn.transactions.clear()

    # 3. Start a fresh transactions.csv and remember the new month
    write_transactions_file("transactions.csv", save_fn.transactions)
    set_current_month(new_label)

    print("Saved " + current + " to " + archive_filename(current) + ".")
    print("Started " + new_label + " with a clean slate.")


# ---- Menu option 8: View Previous Month ----
def view_previous_month():
    labels = list_archived_months()

    if not labels:
        print("No previous months have been archived yet. Use option 7 first.")
        return

    print("\nArchived months:", ", ".join(labels))
    label = input("Which month would you like to view? (YYYY-MM): ").strip()

    month_transactions = read_month_file(label)
    if month_transactions is None:
        print("No archived data found for " + label + ".")
        return
    if len(month_transactions) == 0:
        print("That month has no transactions.")
        return

    total_hours = 0
    total_revenue = 0
    case_revenue = {}
    for t in month_transactions:
        total_hours += t["Hours"]
        total_revenue += t["Amount"]
        if t["Case Number"] not in case_revenue:
            case_revenue[t["Case Number"]] = 0
        case_revenue[t["Case Number"]] += t["Amount"]

    print("\n======= REPORT FOR " + label + " =======")
    print(f"Total Transactions: {len(month_transactions)}")
    print(f"Total Hours: {total_hours:.2f}")
    print(f"Total Revenue: ${total_revenue:.2f}")
    print("\nRevenue by case:")
    for case_number, revenue in case_revenue.items():
        print(f"  {case_number}: ${revenue:.2f}")
