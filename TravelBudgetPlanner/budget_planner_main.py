from budget_plan_class import BudgetPlan
from expense_tracker_class import ExpenseTracker
import matplotlib.pyplot as plt

budget = BudgetPlan()
tracker = ExpenseTracker()

while True:
    print("\n--- Travel Budget Planner ---")
    print("1. View planned budget")
    print("2. View total planned cost")
    print("3. View total spent")
    print("4. Add expense")
    print("5. Show expense chart")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print(budget.data)

    elif choice == "2":
        print("Total Planned Budget:", budget.calculate_total())

    elif choice == "3":
        print("Total Spent:", tracker.get_total_expense())

    elif choice == "4":
        cat = input("Category: ")
        amt = float(input("Amount: "))
        desc = input("Description: ")
        tracker.add_expense(cat, amt, desc)
        print("Expense added!")

    elif choice == "5":
        categories = budget.data["categories"]
        plt.pie(categories.values(), labels=categories.keys(), autopct="%1.1f%%")
        plt.title("Planned Expense Distribution")
        plt.show()

    elif choice == "6":
        print("Thank you for using Travel Budget Planner!")
        break

    else:
        print("Invalid choice")