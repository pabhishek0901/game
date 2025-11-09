import json

def show():
    try:
        with open("expense.json","r") as f:
            return json.load(f)
    except(FileNotFoundError):
        return {}
    
def save(expense):
    with open("expense.json","w") as f:
        json.dump(expense,f,indent=4)

def expense_details(n,expense):
    if n==1:
        name=input("details:")
        category=input("category: ")
        amount=float(input("amount: "))
        note=input("note: ")
        expense[name]={"category": category, "amount": amount, "note": note}

    elif n==2:
        for i,j in expense.items():
            print(i,j)
    return expense

expense=show()
while True:
    n=int(input("enter choice 1-3: "))
    if n==3:
        save(expense)
        break
    expense=expense_details(n,expense)
    save(expense)