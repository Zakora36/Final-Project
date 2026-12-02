#========================
#simulation.py
#========================

# Simulates a month of billing to answer the business question:
# "How many hours should a lawyer work per day to reach their targeted revenue",
# Will also show comparisions between past and present revenue. 

import random
import information_functions as info_fn
import save_update_functions as save_fn
import matplotlib.pyplot as plt
import months

WORKDAYS_IN_MONTH = 20                   
MONTHLY_GOAL = 15000       
TRIALS = 1000   

# Choices tested: (minimum, maximum) billable hours in one day.
# Listed from lightest to heaviest workload.
OPTIONS = [(0, 4), (0, 8), (2, 8), (4, 8), (6, 8)]

#Gets case rates for sim.
def get_rates():
    rates = []
    for details in info_fn.case_info.values():
        rates.append(details["Billing Rate"])
    return rates

#simulate months
def simulate_month(min_hours, max_hours, rates):
    revenue = 0
    for day in range(WORKDAYS_IN_MONTH):
        hours = random.randint(min_hours, max_hours)  
        rate = random.choice(rates)                   
        revenue = revenue + hours * rate
    return revenue

#simulate a single month
def run_single_month():
    rates = get_rates()
    if len(rates) == 0:
        print("No cases loaded, so there are no billing rates to simulate.")
        return

    print()
    print("One simulated month for each daily hours range:")
    print("Hours/day   Revenue this month")
    for option in OPTIONS:
        revenue = simulate_month(option[0], option[1], rates)
        print(f"   {option[0]}-{option[1]}       ${revenue:,.2f}")

    print()
    print(f"Monthly goal: ${MONTHLY_GOAL:,}")

#Calculating the average revenue for the sim
def average_revenue(min_hours, max_hours, rates, trials):
    total = 0
    for trial in range(trials):
        total = total + simulate_month(min_hours, max_hours, rates)
    return total / trials

#Designed simulation
def run_simulation():
    rates = get_rates()
    if len(rates) == 0:
        print("No cases loaded, so there are no billing rates to simulate.")
        return

    results = []
    labels = []

    print()
    print("Simulating", TRIALS, "months for each daily hours range...")
    print("Hours/day   Avg monthly revenue")
    for option in OPTIONS:
        min_hours = option[0]
        max_hours = option[1]
        label = str(min_hours) + "-" + str(max_hours)
        average = average_revenue(min_hours, max_hours, rates, TRIALS)
        labels.append(label)
        results.append(average)
        print(f"   {label}      ${average:,.2f}")

    #Answer to Business Question
    recommended = ""
    for i in range(len(OPTIONS)):
        if results[i] >= MONTHLY_GOAL and recommended == "":
            recommended = labels[i]

    if recommended == "":
        print("\nNone of the options reached the $" + format(MONTHLY_GOAL, ",") +
              " goal. Test higher hour ranges.")
    else:
        print("\nRecommendation: aim for", recommended,
              "billable hours per day to reach the $" + format(MONTHLY_GOAL, ",") + " goal.")

    #Compare current months revenue to past months revenue
    current_total = 0
    for t in save_fn.transactions:
        current_total = current_total + t["Amount"]
    print("\nActual revenue so far this month: $" + format(current_total, ",.2f"))

    past = months.previous_month_revenues()
    if len(past) == 0:
        print("No previous months archived yet to compare against.")
    else:
        for month_label, revenue in past.items():
            print("  " + month_label + ": $" + format(revenue, ",.2f"))

        # Chart
    plt.figure()
    plt.bar(labels, results)
    plt.axhline(MONTHLY_GOAL, color="red", linestyle="--", label="Monthly goal")
    plt.title("Average Monthly Revenue by Billable Hours per Day")
    plt.xlabel("Billable Hours per Day (min-max)")
    plt.ylabel("Avg Monthly Revenue ($)")
    plt.legend()
    plt.savefig("simulation_results.png")
    plt.show()
        