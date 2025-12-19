
import json

class BudgetPlan:
    def __init__(self, filename="budget.json"):
        self.filename = filename
        self.data = self.load_budget()

    def load_budget(self):
        with open(self.filename, "r") as file:
            return json.load(file)

    def save_budget(self):
        with open(self.filename, "w") as file:
            json.dump(self.data, file, indent=4)

    def add_category(self, category, amount):
        self.data["categories"][category] = amount
        self.save_budget()

    def calculate_total(self):
        return sum(self.data["categories"].values())

    def per_person_per_day(self):
        total = self.calculate_total()
        people = self.data["num_people"]
        days = self.data["num_days"]
        return total / (people * days)