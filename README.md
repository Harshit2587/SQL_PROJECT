# 💰 FinTrack Tool

FinTrack is a Command Line Interface (CLI) based personal finance management tool built using **Python, SQLAlchemy, and SQLite**.

It allows users to manage categories, track expenses, set monthly budgets, and generate category-wise reports efficiently.

---

## 🚀 Features

- ➕ Add Expense Categories  
- 💸 Add Expenses with Date and Category  
- 📊 View Category-wise Expense Report  
- 📅 Set Monthly Budget  
- 🔎 Search Expenses by Date  
- 🗃️ SQLite Database Integration  

---

## 🛠️ Tech Stack

- Python  
- SQLAlchemy (ORM)  
- SQLite  
- CLI (Command Line Interface)  

---

## 📂 Project Structure

```
FinTrack/
│
├── app.py          # Main application (CLI logic)
├── models.py       # Database models (Category, Expense, Budget)
├── database.py     # Database connection setup
└── fintrack.db     # SQLite database (auto-created)
```

---

## 🗄️ Database Schema

### Category
- id (Primary Key)
- name

### Expense
- id (Primary Key)
- title
- amount
- date
- category_id (Foreign Key → Category)

### Budget
- id (Primary Key)
- month
- limit

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/fintrack.git
cd fintrack
```

### 2️⃣ Install Dependencies

```bash
pip install sqlalchemy
```

### 3️⃣ Run the Application

```bash
python app.py
```

The SQLite database (`fintrack.db`) will be created automatically on first run.

---

## 🖥️ How to Use

After running the program, you will see the following menu:

```
1. Add Category
2. Add Expense
3. View Category Report
4. Set Monthly Budget
5. Search Expense by Date
6. Exit
```

Enter the number corresponding to the action you want to perform.

---

## 📊 Example Workflow

1. Add categories such as Food, Travel, Rent  
2. Add expenses under respective categories  
3. View category-wise expense summary  
4. Set a monthly budget limit  
5. Search expenses by specific date  

---

## 🎯 Future Enhancements

- Budget limit alerts  
- Edit & delete expense functionality  
- Monthly financial summary  
- Graphical dashboard (Streamlit/Flask integration)  
- User authentication system  

---

## 👨‍💻 Author

Your Name  
B.Tech CSE Student  
Interested in Python, Backend Development & Data Analytics  

---

⭐ If you found this project useful, consider giving it a star!
