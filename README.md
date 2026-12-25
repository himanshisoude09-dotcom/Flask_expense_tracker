# Expense Tracker (Flask Mini Project)

A simple web app to record expenses and see the total spent.

## Features
- Add an expense (name, amount, category) through a form
- View all expenses with the total
- Friendly error messages for blank or invalid input

## Routes
| Route | Method | Purpose |
|---|---|---|
| `/` | GET | Form to add an expense |
| `/add` | POST | Validate and save the expense, show result |
| `/expenses` | GET | List expenses and total |
| `/about` | GET | About the app |

## How to run
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

Data is stored in memory, so it is cleared when the app restarts.

## Screenshots
![Home](screenshots/home.png)
![Result](screenshots/result.png)
![Expenses](screenshots/expenses.png)
![Error](screenshots/error.png)
