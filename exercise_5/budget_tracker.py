import datetime

def validate_month(month_str):
    """Validate YYYY-MM format"""
    try:
        datetime.datetime.strptime(month_str, "%Y-%m")
        return True
    except ValueError:
        return False

def input_month(prompt="Enter month (YYYY-MM): "):
    while True:
        month = input(prompt).strip()
        if validate_month(month):
            return month
        print("Invalid format! Example: 2024-01")

def add_entry(data, entry_type):
    month = input_month()
    category = input(f"Enter {entry_type} category: ").strip().title()
    try:
        amount = float(input(f"Enter {entry_type} amount: "))
    except ValueError:
        print("Invalid amount!")
        return

    if month not in data:
        data[month] = {"income": {}, "expenses": {}}
    data[month][entry_type][category] = data[month][entry_type].get(category, 0) + amount
    print(f"{entry_type.title()} '{category}' added for {month}: ${amount:.2f}")

def set_budget_limits(budgets):
    print("\nSet monthly budget limits per category (type 'done' to finish):")
    while True:
        category = input("Category: ").strip().title()
        if category.lower() == "done":
            break
        try:
            limit = float(input(f"Limit for {category}: "))
            budgets[category] = limit
        except ValueError:
            print("Enter a valid number!")

def format_currency(amount):
    return f"${amount:,.2f}"

def show_month_summary(data, budgets):
    month = input_month("\nEnter month to view summary (YYYY-MM): ")
    if month not in data:
        print("No data for this month.")
        return

    income = data[month].get("income", {})
    expenses = data[month].get("expenses", {})
    total_income = sum(income.values())
    total_expenses = sum(expenses.values())
    net_savings = total_income - total_expenses
    savings_percent = (net_savings / total_income * 100) if total_income > 0 else 0

    # Month name
    month_name = datetime.datetime.strptime(month, "%Y-%m").strftime("%B %Y")
    print(f"\n=== PERSONAL BUDGET TRACKER ===\nMonth: {month_name}")

    print("\n FINANCIAL SUMMARY")
    print(f"Total Income: {format_currency(total_income)}")
    print(f"Total Expenses: {format_currency(total_expenses)}")
    print(f"Net Savings: {format_currency(net_savings)} ({savings_percent:.1f}%)")

    # Expense Breakdown
    print("\n EXPENSE BREAKDOWN")
    if expenses:
        total = sum(expenses.values())
        max_bar = 30
        for cat, amt in expenses.items():
            percent = (amt / total) * 100
            bar_len = int(percent / 100 * max_bar)
            bar = "█" * bar_len + "░" * (max_bar - bar_len)
            print(f"{cat:12} {bar} {format_currency(amt)} ({percent:.1f}%)")
    else:
        print("No expenses recorded.")

    # Budget Alerts
    print("\n BUDGET ALERTS:")
    alert_found = False
    for cat, spent in expenses.items():
        if cat in budgets:
            limit = budgets[cat]
            if spent > limit:
                over = spent - limit
                percent_used = spent / limit * 100
                print(f"{cat}: {format_currency(over)} over budget ({percent_used:.0f}% of limit)")
                alert_found = True
    if not alert_found:
        print("No budget alerts this month.")

def main():
    data = {
        "2024-01": {
            "income": {"Salary": 3200},
            "expenses": {"Food": 430, "Transport": 200, "Housing": 800}
        }
    }
    budgets = {"Food": 400, "Transport": 250, "Housing": 900}

    while True:
        print("\n=== BUDGET TRACKER MENU ===")
        print("1. Add income")
        print("2. Add expense")
        print("3. Set budget limits")
        print("4. Show month summary")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_entry(data, "income")
        elif choice == "2":
            add_entry(data, "expenses")
        elif choice == "3":
            set_budget_limits(budgets)
        elif choice == "4":
            show_month_summary(data, budgets)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Enter 1-5.")

if __name__ == "__main__":
    main()
