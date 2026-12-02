#==========================
# Reports mod
#==========================
import matplotlib.pyplot as plt
import information_functions as info_fn
import save_update_functions as save_fn

CHART_COLOR = "#6A4C93"    # main color used for all charts (purple)

#----- Charts! -----
def billing_charts():

    if not save_fn.transactions:
        print("No transactions available to create charts.")
        return

    case_revenue = {}
    daily_revenue = {}
    cases = []
    revenue = []

    for transaction in save_fn.transactions:
        case_number = transaction["Case Number"]
        amount = transaction["Amount"]

        if case_number not in cases:
            cases.append(case_number)
            revenue.append(amount)
        else:
            index = cases.index(case_number)
            revenue[index] = revenue[index] + amount

    # --- Chart 1 ---
    # Sort so the highest-earning case ends up at the top
    pairs = sorted(zip(cases, revenue), key=lambda pair: pair[1])
    pairs = pairs[-10:]    # keep only the top 10 cases so the chart stays readable
    sorted_cases = [pair[0] for pair in pairs]
    sorted_revenue = [pair[1] for pair in pairs]

    plt.figure(figsize=(10, 6))
    bars = plt.barh(sorted_cases, sorted_revenue, color=CHART_COLOR)
    plt.title("Top 10 Cases by Revenue", fontsize=16, fontweight="bold")
    plt.xlabel("Revenue ($)")
    plt.ylabel("Case Number")
    plt.xlim(0, max(sorted_revenue) * 1.15)    # leave room for the labels
    plt.grid(axis="x", linestyle="--", alpha=0.4)

    # Dollar amount at the end of each bar
    for bar, value in zip(bars, sorted_revenue):
        plt.text(value + 10, bar.get_y() + bar.get_height() / 2,
                 f"${value:,.0f}", va="center")

    plt.tight_layout()
    plt.savefig("revenue_by_case.png", dpi=150)
    plt.show()

    # Start fresh lists for Chart 2 (revenue per date)
    dates = []
    revenue = []

    for transaction in save_fn.transactions:
        date = transaction["Date"]
        amount = transaction["Amount"]

        if date not in dates:
            dates.append(date)
            revenue.append(amount)
        else:
            index = dates.index(date)
            revenue[index] = revenue[index] + amount

    # --- Chart 2 ---
    plt.figure(figsize=(10, 6))
    plt.plot(dates, revenue, marker="o", color=CHART_COLOR, linewidth=2)
    plt.title("Revenue Over Time", fontsize=16, fontweight="bold")
    plt.xlabel("Date")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45, ha="right")
    plt.grid(linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig("revenue_over_time.png", dpi=150)
    plt.show()


# --- Gen Text Report ---
def report():
    if not save_fn.transactions:
        print("No transactions available to generate a report.")
        return
    total_hours = 0
    total_revenue = 0
    case_revenue = {}

     # Calculate totals and group revenue by case
    max_case_rev = 0
    highest_case = ""
    for transaction in save_fn.transactions:

        case_number = transaction["Case Number"]
        hours = transaction["Hours"]
        amount = transaction["Amount"]
       
        total_hours += hours
        total_revenue += amount

        if case_number not in case_revenue:
            case_revenue[case_number] = 0

        case_revenue[case_number] += amount
        if case_revenue[case_number] > max_case_rev:
            max_case_rev = case_revenue[case_number]
            highest_case = case_number
    # Calculate averages
    total_transactions = len(save_fn.transactions)
    average_transaction = total_revenue / total_transactions

    print("\n======= LEGAL BILLING REPORT =======")
    print(f"Total Transactions: {total_transactions}")
    print(f"Total Hours: {total_hours:.2f}")
    print(f"Total Revenue: ${total_revenue:.2f}")
    print(f"Average Transaction: ${average_transaction:.2f}")

    print("\n======= TOP REVENUE CASE =======")
    print(f"Case Number: {highest_case}")
    print(f"Revenue Generated: ${case_revenue[highest_case]:.2f}")

    print("\n======= REVENUE BY CASE =======")

    for case_number, revenue in case_revenue.items():
        print(f"{case_number}: ${revenue:.2f}")

# ---- Calculate Amount -----
def billing_calculation(case_number, hours):

    rate = info_fn.case_info[case_number]["Billing Rate"]

    amount = hours * rate

    return amount
