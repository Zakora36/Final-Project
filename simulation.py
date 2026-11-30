#========================
#simulation.py
#========================

# Simulates a month of billing to answer the business question:
# "How many hours should a lawyer work per day to reach their targeted revenue",
# Will also show comparisions between past and present revenue. 

import random
import information_functions as info_fn
import save_update_functions as save_fn
import months

WORKDAYS_IN_MONTH = 20                   
MONTHLY_GOAL = 15000       

# Choices tested: (minimum, maximum) billable hours in one day.
# Listed from lightest to heaviest workload.
OPTIONS = [(0, 4), (0, 8), (2, 8), (4, 8), (6, 8)]

#Gets case rates for sim.
def get_rates():
    rates = []
    for details in info_fn.case_info.values():
        rates.append(details["Billing Rate"])
    return rates

#Month sim
def simulate_month(min_hours, max_hours, rates):
    revenue = 0
    for day in range(WORKDAYS_IN_MONTH):
        hours = random.randint(min_hours, max_hours)  
        rate = random.choice(rates)                   
        revenue = revenue + hours * rate
    return revenue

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