#==========================
# Main module
#==========================
import save_update_functions as save_fn
import information_functions as info_fn
import reports
import months
import simulation



#Display the menu options to user    
def show_menu():
    print("\n======= LAW FIRM BILLING SYSTEM =======")
    print("1. Show Client List")
    print("2. Record Transactions")
    print("3. Show Client Transactions")
    print("4. Show Monthly report")
    print("5. Start New Month")
    print("6. View Previous Month")
    print("7. Show Chart")
    print("8. Run 30-Day Billing Simulation")
    print("9. Save and Exit")

    
info_fn.load_cases()
info_fn.load_transactions()


while True:
    show_menu()
    print("Current month:", months.get_current_month())
    menu_option = input("\nSelect Option: ")

    if menu_option == "1":
        info_fn.show_clients()
    elif menu_option == "2":
        save_fn.record_transaction()
    elif menu_option == "3":
        info_fn.view_transactions()
    elif menu_option == "4":
        reports.report() 
    elif menu_option == "5":
        months.start_new_month()   
    elif menu_option == "6":
        months.view_previous_month() 
    elif menu_option == "7":
        reports.billing_charts()  
    elif menu_option == "8":
        simulation.run_simulation()
    elif menu_option == "9":
        print("Menu Closed")  
        save_fn.save_cases()
        save_fn.save_transactions()
        break
    else:
        print("Please enter the commands number(1-11)")
