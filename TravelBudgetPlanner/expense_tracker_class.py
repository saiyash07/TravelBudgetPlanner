
import csv
from datetime import date

class ExpenseTracker:
    def __init__(self, filename="expense_log.csv"):
        self.filename = filename

    def add_expense(self, category, amount, description=""):
        with open(self.filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date.today(), category, amount, description])

    def get_total_expense(self):
        total = 0
        with open(self.filename, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                total += float(row["amount"])
        return total