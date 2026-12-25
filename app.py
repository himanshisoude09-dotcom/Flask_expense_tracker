"""Expense Tracker - a beginner Flask mini project."""
import math

from flask import Flask, render_template, request

app = Flask(__name__)

CATEGORIES = ["Food", "Travel", "Study", "Shopping", "Other"]
expenses = []  # kept in memory, so it is cleared when the app restarts


def total_amount():
    return sum(item["amount"] for item in expenses)


@app.route("/")
def home():
    return render_template("index.html", categories=CATEGORIES)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/expenses")
def show_expenses():
    return render_template("expenses.html", expenses=expenses, total=total_amount())


@app.route("/add", methods=["POST"])
def add_expense():
    name = request.form.get("name", "").strip()
    amount_text = request.form.get("amount", "").strip()
    category = request.form.get("category", "")

    error = None
    amount = 0.0
    if not name or not amount_text:
        error = "Please fill in both the expense name and the amount."
    elif category not in CATEGORIES:
        error = "Please choose a category from the list."
    else:
        try:
            amount = float(amount_text)
        except ValueError:
            error = "Amount must be a number, for example 150 or 99.50."
        else:
            if not math.isfinite(amount) or amount <= 0:
                error = "Amount must be a number greater than zero."

    if error:
        return render_template("index.html", categories=CATEGORIES, error=error,
                               name=name, amount=amount_text,
                               selected=category), 400

    expense = {"name": name, "amount": amount, "category": category}
    expenses.append(expense)
    return render_template("result.html", expense=expense, total=total_amount(),
                           count=len(expenses))


if __name__ == "__main__":
    app.run(debug=True)
