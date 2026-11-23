#==========================
# Reports mod
#==========================
import matplotlib.pyplot as plt
import information_functions as info_fn
import save_update_functions as save_fn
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
    plt.figure()
    plt.bar(cases, revenue)
    plt.title("Revenue by Case")
    plt.xlabel("Case Number")
    plt.ylabel("Revenue ($)")
    plt.savefig("revenue_by_case.png")
    plt.show()   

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
    plt.figure()
    plt.plot(dates, revenue, marker="o")
    plt.title("Revenue Over Time")
    plt.xlabel("Date")
    plt.ylabel("Revenue ($)")
    plt.savefig("revenue_over_time.png") 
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