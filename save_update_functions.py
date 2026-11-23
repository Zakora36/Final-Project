#=====================
#save_update_functions
#=====================
import information_functions as info_fn

transactions = []

#------ Record Transaction ------
def record_transaction():

    case_number = input("Enter the case number: ")

    # Check if the case exists
    if case_number not in info_fn.case_info:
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
    rate = info_fn.case_info[case_number]["Billing Rate"]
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

# --- Saves Cases ----
def save_cases():
    with open("cases.csv", "w") as file:

        file.write("Case Number,Client,Court,Billing Rate\n")

        for case_number, details in info_fn.case_info.items():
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