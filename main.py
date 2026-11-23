import matplotlib.pyplot as plt

transactions = []
client_hours = {}

#---- Loads in cases-----
def load_cases():
    global case_info
    case_info = {}

    try:
        with open("cases.csv", "r") as file:
            next(file)  # Skip the header

            for line in file:
                line = line.strip()
                case_number, client, court, rate = line.split(",")

                case_info[case_number] = {
                    "Client": client,
                    "Court": court,
                    "Billing Rate": float(rate)
                }

    except FileNotFoundError:
        print("No existing case file found.")

    return case_info

# ---- Calculate Amount -----
def billing_calculation(case_number, hours):

    rate = case_info[case_number]["Billing Rate"]

    amount = hours * rate

    return amount

#----- Load Transactions -----
def load_transactions():
    global transactions
    transactions = []

    try:
        with open("transactions.csv", "r") as file:
            next(file)  # Skips header

            for line in file:
                line = line.strip()

                case_number, date, hours, description, amount = line.split(",")
                hours = float(hours)
                amount = billing_calculation(case_number, hours)
                transactions.append({
                    "Case Number": case_number,
                    "Date": date,
                    "Hours": float(hours),
                    "Description": description,
                    "Amount": float(amount)})

    except FileNotFoundError:
        print("No existing transaction file found.")

    return transactions


#------ Record Transaction ------
def record_transaction():

    case_number = input("Enter the case number: ")

    # Check if the case exists
    if case_number not in case_info:
        print("Error: Case number does not exist.")
        return

    date = input("Enter the date (YYYY-MM-DD): ")

    try:
        hours = float(input("Enter hours worked: "))

        if hours <= 0:
            print("Error: Hours must be greater than zero.")
            return

    except ValueError:
        print("Error: Please enter a valid number of hours.")
        return

    description = input("Enter a description of the work: ")

    #-Calc Amount-
    rate = case_info[case_number]["Billing Rate"]
    amount = hours * rate

    #- transaction dictionary -
    transaction = {
        "Case Number": case_number,
        "Date": date,
        "Hours": hours,
        "Description": description,
        "Amount": amount
    }

    transactions.append(transaction)

    print("Transaction recorded successfully!")
    print(f"Total amount billed: ${amount:.2f}")


 #------ View Transactions ------
def view_transactions():

    if not transactions:
        print("No transactions have been recorded.")
        return

    for transaction in transactions:
        print("-------------------------")
        print("Case:", transaction["Case Number"])
        print("Date:", transaction["Date"])
        print("Hours:", transaction["Hours"])
        print("Description:", transaction["Description"])
        print(f"Amount: ${transaction['Amount']:.2f}")


# --- Saves Cases ----
def save_cases():
    with open("cases.csv", "w") as file:

        file.write("Case Number,Client,Court,Billing Rate\n")

        for case_number, details in case_info.items():
            line = (
                case_number + "," +
                details["Client"] + "," +
                details["Court"] + "," +
                str(details["Billing Rate"]) + "\n"
            )

            file.write(line)

    print("Cases saved successfully!")


#---- Saves Transactions -----

def save_transactions():
    with open("transactions.csv", "w") as file:

        file.write("Case Number,Date,Hours,Description,Amount\n")

        for transaction in transactions:

            line = (
                transaction["Case Number"] + "," +
                transaction["Date"] + "," +
                str(transaction["Hours"]) + "," +
                transaction["Description"] + "," +
                str(transaction["Amount"]) + "\n"
            )

            file.write(line)

    print("Transactions saved successfully!")

# ---- Shows Client info
def show_clients():
    print("\n======= CLIENT LIST =======")

    for case_number, details in case_info.items():
        print(f"\nCase Number: {case_number}")
        print(f"Client: {details['Client']}")
        print(f"Court: {details['Court']}")
        print(f"Billing Rate: ${details['Billing Rate']:.2f}")


# --- Gen Text Report ---
def report():
    if not transactions:
        print("No transactions available to generate a report.")
        return
    total_hours = 0
    total_revenue = 0
    case_revenue = {}

     # Calculate totals and group revenue by case
    max_case_rev = 0
    highest_case = ""
    for transaction in transactions:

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
    total_transactions = len(transactions)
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



#----- Charts! -----

def billing_charts():

    if not transactions:
        print("No transactions available to create charts.")
        return

    case_revenue = {}
    daily_revenue = {}
    cases = []
    revenue = []

    for transaction in transactions:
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

    for transaction in transactions:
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


#Display the menu options to user    
def show_menu():
    print("\n======= LAW FIRM BILLING SYSTEM =======")
    print("1. Show Client List")
    print("2. Record Transactions")
    print("3. Record or Update Billing Rate")
    print("4. Show Client Transactions")
    print("5. Show Total Hours by Billing Rate")
    print("6. Show Monthly report")
    print("7. Start New Month")
    print("8. View Previous Month")
    print("9. Show Chart")
    print("10. Run 30-Day Billing Simulation")
    print("11. Save and Exit")

    
load_cases()
load_transactions()

while True:
    show_menu()

    menu_option = input("\nSelect Option: ")

    if menu_option == "1":
        show_clients()
    elif menu_option == "2":
        record_transaction()

    elif menu_option == "3":
        print("Coming soon")
    elif menu_option == "4":
        view_transactions()
    elif menu_option == "5":
        print("Coming soon")
    elif menu_option == "6":
        report() 
    elif menu_option == "7":
        print("Coming soon")   
    elif menu_option == "8":
        print("Coming soon")  
    elif menu_option == "9":
        billing_charts()  
    elif menu_option == "10":
        print("Coming soon")
    elif menu_option == "11":
        print("Menu Closed")  
        save_cases()
        save_transactions()
        break
    else:
        print("Please enter the commands number(1-11)")

#Need add client button 
#need update client button
#Update Menu Options 