# Lawfirm Billing System

## Business Problem
Newly established lawfirm needs a more efficent and accurate way to record the their expected billing from clients then using multiple different softwares to record rates and hours and manually adding all the biliing totals together. 

## Business Question
How much gross billable revenue has the firm generated this month, and how does it compare to previous months? What is the optimal amount of hours the firms lawyer should work in a day to obtain a goal of $15,000 in monthly revenue?

## How to Run

1. Clone the repository:

   ```
   git clone https://github.com/Zakora36/Final-Project.git
   cd Final-Project
   ```

2. Install the libraries this app uses:

   ```
   pip install matplotlib
   ```

3. Run the app (use `python3` on a Mac):

   ```
   python main.py
   ```

4. Choose an option from the menu. Choose 9 to save and exit.

## Menu Options
1. Show Client List
2. Record Transactions
3. Show Client Transactions
4. Show Monthly report
5. Start New Month
6. View Previous Month
7. Show Chart
8. Run 30-Day Billing Simulation
9. Save and Exit

## Files
- 'main.py' - runs menu
- 'save_update_functions.py' - Functions for saving and updating
- 'information_functions.py' - Functions for loading and viewing info
- 'months.py' - Functions for saving previous month records and resetting transactions for new months
- 'reports.py' - Charts and report data functions
- 'simulation.py'- Functions for running simulations on monthly revenue dependent on hours worked
- 'cases.csv' - case data
- 'transactions.csv' - current months stored transactions
- 'transactions_2026-08.csv' - August transaction records
- 'transaction_2026-09.csv' - Septembers transaction records
- 'transaction_2026-10.csv' - Octobers transaction records
- 'revenue_by_case.png' - Chart comparing revenue earned between cases
- 'revenue_over_time.png' - Chart showing the progression of the lawfirms revenue
- 'simulation_results.png' - Chat showing simulation results
- 'current_month.txt' - Text file with transactions from the current month


## Charts
![Compares revenue between cases](revenue_by_case.png)
Case #CR-23455 has made more revenue then the two others thus far, could depend on type of case, location, or billing rate.

![Progression of revenue over time](revenue_over_time.png)
The revenue went up at the end of November. 

![Simulation results](simulation_results.png)
The results from our simulation

## Simulation
**Question:** How many hours should a laywer work per day to achieve a revenue of $15,000 by the end of the month.

**How it works:** Each month there is a random number of hours a lawyer works per workday (0-4, 0-8, 2-8, 4-8, 6-8).
I simulated 1,000 months for those hours per day and compared the overall averages by the amount of revenue and targeted goal.
Through this I was able to determine the most consistent and feasible hours that the lawyer should work given their goal.

![Simulation results](simulation_results.png)

**Recomendation:** Working 6-8 hours consistently throughout the work week will yield the highest result of passing the targeted goal.

**Assumptions:** The simulation assumes every one of the 20 working days is independent and equally likely to bill anywhere in its hours range, that there is always enough work to fill those hours at a randomly chosen case's fixed rate, and that all hours billed are paid, with no unbillable time, costs, or burnout.

## Author
Koryn Bedwell