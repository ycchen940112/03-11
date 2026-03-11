#
# Shawn, 2026/3/11
# Shawn_W3.py
# Practice Lists
#

# Create and access a list
sales_regions = ["North", "South", "East", "West", "Central"]

#print("First region:", sales_regions[-2])       # index starts at 0
#print("Last region:", sales_regions[-1])        # -1 = last item
#print("Regions 3-5:", sales_regions[3:5])       # slicing

 
# Sorting lists
scores = [88, 72, 95, 61, 84, 99, 77]
scores_sorted = sorted(scores, reverse=False)   # high to low
print("Ranked scores:", scores_sorted)


# Create a dictionary for a customer record
#customer = {
#    "id"          : "C-10482",
#    "name"        : "GlobalTech Ltd",
#    "industry"    : "Technology",
#    "annual_spend": 285_000,
#    "active"      : True
#}

# Access values by key
#print("Customer:", customer["name"])
#print("Industry:", customer["industry"])
#print(f"Spend:   ${customer['annual_spend']:,}")


# A list of dictionaries — mimics a simple database table
#employees = [
#    {"name": "Alice",   "dept": "Sales",   "salary": 72_000},
#    {"name": "Bob",     "dept": "Finance", "salary": 85_000},
#    {"name": "Carol",   "dept": "Sales",   "salary": 69_000},
#    {"name": "David",   "dept": "IT",      "salary": 92_000},
#]

# Filter: Sales department only
#sales_team = [e for e in employees if e["dept"] == "IT"]
#avg_sales_salary = sum(e["salary"] for e in sales_team) / len(sales_team)

#print(f"Average Sales Salary: ${avg_sales_salary:,.2f}")

#
# Shawn, 2026/3/11
# Shawn_W3.py
# Practice Lists
#

# 1.Print the name and purchase amount of all East region customers.
customers = [
    {"name": "Apex Corp",    "region": "East",  "purchases": 34_000},
    {"name": "BlueSky LLC",  "region": "West",  "purchases": 87_500},
    {"name": "CoreTech",     "region": "East",  "purchases": 12_200},
    {"name": "Delta Group",  "region": "West",  "purchases": 56_000},
    {"name": "Edge Systems", "region": "East",  "purchases": 29_800},
]
east_customers = [e for e in customers if e["region"] == "East"]
for c in east_customers:
    print(f"East customer: {c["name"]} ${c["purchases"]:,.2f}")
# 3.Add a new customer {"name": "Fusion Inc", "region": "North", "purchases": 44_000} to the list.
customers.append({"name": "Fusion Inc", "region": "North", "purchases": 44_000})

# 2.Calculate and print the total purchases for the West region.
west_customers = [e for e in customers if e["region"] == "West"]
total_purchases = sum(e["purchases"] for e in west_customers) 
print(f"Total Purchases for the west region: ${total_purchases :,.2f}")

# 4.Find and print the name of the customer with the highest total purchases.
highest_purchase= max(customers, key=lambda c: c["purchases"])
print(f"Highest total purchases: {highest_purchase["name"]} ${highest_purchase["purchases"] :,.2f}")

