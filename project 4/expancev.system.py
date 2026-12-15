import json
import uuid
from datetime import datetime
class Expense:
    def __init__(self,amount,category,description):
        self.amount = amount
        self.category = category
        self.description = description
        self.expense_id = str(uuid.uuid4())[:8]
        self.date = datetime.now().strftime("%Y-%m-%d")
    def dispaly(self):
        print("amount",self.amount)
        print("category",self.category)
        print("description",self.description)
def edit_expense():
    expense_id = input("ENTER EXPENSE ID : = ")
    for expense in expanses:
        if expense.get("expense_id") == expense_id:
            print(" ExPENSE FOUND")
            print(expense)
            new_amount = int(input("enter your new amount"))
            new_category = input("enter your new category")
            new_description = input("enter your new descrpton")
            expense["amount"] = new_amount
            expense["category"] = new_category
            expense["descrption"] = new_description
            break
def delate_expense():
    expense_id = input("enter your expanse id")
    found = False
    for expense in expanses:
            if expense.get("expense_id") == expense_id:
                print(" ExPENSE FOUND")
                print(expense)
                expanses.remove(expense)
                print("DELATE SUCCESFULLAY")
    if not found:
        print(" ID IS NOT FOUND")
def date_wise_report():
    search_date = input("enter date (YYYY-MM-DD"  )
    total = 0
    for expense in expanses:
        if expense.get("date") == search_date:
            total += expense["amount"]
            print(expense)
    print("total",total)
def monthly_report():
    search_monthly = input("enter your monthly to serch = ")
    total = 0
    found = 0

    for expense in expanses:
            if expense.get("date", "")[:7] == search_monthly:
                total += expense["amount"]
                print(expense)
                found = True
    if found:
        print("monthly total is = ",total)
    else:
        print("momthly total is not found")
def search_category():
    search_category = input("enter you catogroy to search")
    found = False
    for expense in expanses:
        if expense["category"]==search_category:
            found = True
            print("amount:",expense["amount"])
            print("description:",expense["description"])
            print("category:",expense["category"])
    if not found:
        print("no expense found")
expanses = []
income = 0
try:
    with open("transactions.json","r") as file:
        data = json.load(file)
        if isinstance(data,dict):
            income = data["income"]
            expanses = data["expenses"]
        else:
            expanses = data
except (FileNotFoundError,json.JSONDecodeError):
    expanses = []
    income = 0
print(expanses)
if income == 0:
    income = float(input("enter you income = "))
print(income)
def add_expense():
    while True:
        try:
            amount = int(input("enter amount =  "))
        except ValueError:
            print("enter your valied no")
            continue
        
            if amount <= 0:
                print("amount will be geter than 0")
                continue
        category = input("enter your category = ")
        description = input("enter descrption = ")
        if not category or not description:
            print("cateogory or descarption is not empty")
            continue
        expense_obj = Expense(amount,category,description)
        expanses.append(expense_obj.__dict__)
        print(expanses)
        choice = input("add more yes/no  ")
        if choice == "no":
            break
#edit_expense()
#delate_expense()
#date_wise_report()
#monthly_report()
while  True:
    print("\n ===== EXPENSE TARCKER ======")
    print("1.ADD EXPENSE")
    print("2.EDIT EXPENSE")
    print("3.DELETE EXPENSE")
    print("4.CATEGORY WISE REPORT")
    print("5.DATE WISE REPORT")
    print("6.MONTHLY REPORT")
    print("7.EXIT")

    choice = input("ENTER YOUR CHOISE = ")
    if choice =="1":
        print("ADD EXPENSE selected")
        add_expense()
    elif choice == "2":
        print("EDIT EXPENSE selected")
        edit_expense()
    elif choice == "3":
        print("DELETE EXPENSE selected")
        delate_expense()
    elif choice == "4":
        print("CATEGORY WISE REPORT selected")
        search_category()
    elif choice == "5":
        print("DATE WISE REPORT selected")
        date_wise_report()
    elif choice == "6":
        print("MONTHLY REPORT selected")
        monthly_report()
    elif choice == "7":
        print("EXIT selected")
        break
    else:
        print("INVALIED CHOISE")
categor_totals = {}
for expense in expanses:
    category = expense["category"]
    amount = expense["amount"]

    if category in categor_totals:
        categor_totals[category] += amount
    else:
        categor_totals[category] = amount
total_expenses = sum(expense["amount"] for expense in expanses)
print("\ncatorgory wise report ")
for category,  total in categor_totals.items():
    parcentage = (total / total_expenses)*100 if total_expenses else 0
    print(category,":",total,":",round(parcentage,2), "%")
    
with open("transactions.json","w") as file:
    data = {
        "income": income, 
        "expenses": expanses
    }
    json.dump(data,file,indent=4)
total = 0
for expense in expanses:
     total += expense["amount"]
print("total expenses ",total)
blance = income - total
print("REMNIG BLANCE ", blance)

