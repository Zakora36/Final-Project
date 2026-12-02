#==================
#Info Functions
#==================
import save_update_functions as save_fn
import reports 


#----- Load Transactions -----
#imports the transactions into the app for the code to run on
def load_transactions():
    save_fn.transactions.clear()

    try:
        with open("transactions.csv", "r") as file:
            next(file)  # Skips header

            for line in file:
                line = line.strip()
                case_number, date, hours, description, amount = line.split(",")
                hours = float(hours)
                amount = reports.billing_calculation(case_number, hours)

                save_fn.transactions.append({
                    "Case Number": case_number,
                    "Date": date,
                    "Hours": hours,
                    "Description": description,
                    "Amount": amount
                })

    except FileNotFoundError:
        print("No existing transaction file found.")

    return save_fn.transactions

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

 #------ View Transactions ------

# ---- Shows Client info
def show_clients():
    print("\n======= CLIENT LIST =======")

    for case_number, details in case_info.items():
        print(f"\nCase Number: {case_number}")
        print(f"Client: {details['Client']}")
        print(f"Court: {details['Court']}")
        print(f"Billing Rate: ${details['Billing Rate']:.2f}")

# ---- Show Transactions ----
def view_transactions():

    if not save_fn.transactions:
        print("No transactions have been recorded.")
        return

    for transaction in save_fn.transactions:
        print("-------------------------")
        print("Case:", transaction["Case Number"])
        print("Date:", transaction["Date"])
        print("Hours:", transaction["Hours"])
        print("Description:", transaction["Description"])
        print(f"Amount: ${transaction['Amount']:.2f}")