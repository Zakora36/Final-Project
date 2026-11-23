
import save_update_functions as save_fn
import information_functions as info_fn
import reports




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

    
info_fn.load_cases()
info_fn.load_transactions()

while True:
    show_menu()

    menu_option = input("\nSelect Option: ")

    if menu_option == "1":
        info_fn.show_clients()
    elif menu_option == "2":
        save_fn.record_transaction()

    elif menu_option == "3":
        print("Coming soon")
    elif menu_option == "4":
        info_fn.view_transactions()
    elif menu_option == "5":
        print("Coming soon")
    elif menu_option == "6":
        reports.report() 
    elif menu_option == "7":
        print("Coming soon")   
    elif menu_option == "8":
        print("Coming soon")  
    elif menu_option == "9":
        reports.billing_charts()  
    elif menu_option == "10":
        print("Coming soon")
    elif menu_option == "11":
        print("Menu Closed")  
        save_fn.save_cases()
        save_fn.save_transactions()
        break
    else:
        print("Please enter the commands number(1-11)")

#Need add client button 
#need update client button
#Update Menu Options 