from database import session
from models import Category, Expense, Budget
from sqlalchemy import text


def add_category():
    name = input("Enter category name: ")
    c = Category(name=name)
    session.add(c)
    session.commit()
    print("Category added successfully")


def add_expense():
    title = input("Title: ")
    amount = float(input("Amount: "))
    date = input("Date (YYYY-MM-DD): ")
    cat_id = int(input("Category ID: "))

    e = Expense(title=title, amount=amount, date=date, category_id=cat_id)
    session.add(e)
    session.commit()
    print("Expense added successfully")


def view_category_report():
    query = text("""
    SELECT categories.name, SUM(expenses.amount)
    FROM categories
    JOIN expenses
    ON categories.id = expenses.category_id
    GROUP BY categories.name
    """)
    result = session.execute(query)
    for row in result:
        print(row)


def set_budget():
    month = input("Month (YYYY-MM): ")
    limit = float(input("Budget limit: "))

    b = Budget(month=month, limit=limit)
    session.add(b)
    session.commit()
    print("Budget set successfully")


def search_by_date():
    d = input("Enter date: ")
    data = session.query(Expense).filter_by(date=d).all()
    for e in data:
        print(e.title, e.amount)


while True:
    print("""
1. Add Category
2. Add Expense
3. View Category Report
4. Set Monthly Budget
5. Search Expense by Date
6. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        add_category()
    elif choice == "2":
        add_expense()
    elif choice == "3":
        view_category_report()
    elif choice == "4":
        set_budget()
    elif choice == "5":
        search_by_date()
    elif choice == "6":
        break
    else:
        print("Invalid choice")
