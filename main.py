expenses = []

def add_expense():
    category = input("Шығын санаты: ")
    date = input("Күні (DD.MM.YYYY): ")
    amount = float(input("Сомасы (теңге): "))

    if amount <= 0:
        print("Қате! Сома оң сан болуы керек.")
        return

    expense = {
        "category": category,
        "date": date,
        "amount": amount
    }

    expenses.append(expense)
    print("Шығын сәтті қосылды!")

def show_expenses():
    print("\n--- ШЫҒЫНДАР ТІЗІМІ ---")
    for expense in expenses:
        print(
            expense["category"],
            expense["date"],
            expense["amount"], "тг"
        )

def show_total():
    total = sum(item["amount"] for item in expenses)
    print("Жалпы шығын:", total, "тг")

def category_total():
    category = input("Санатты енгізіңіз: ")

    total = sum(
        item["amount"]
        for item in expenses
        if item["category"].lower() == category.lower()
    )

    print(category, "бойынша жалпы шығын:", total, "тг")

while True:
    print("\n===== ШЫҒЫНДАР ЕСЕБІ =====")
    print("1. Шығын қосу")
    print("2. Шығындар тізімі")
    print("3. Жалпы соманы есептеу")
    print("4. Санат бойынша есептеу")
    print("5. Шығу")

    choice = input("Таңдаңыз: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        category_total()
    elif choice == "5":
        break
    else:
        print("Қате таңдау!")