
from flask import Flask, request, jsonify
from datetime import datetime
from collections import defaultdict

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Expense Tracker API",
        "available_routes": [
            "/add",
            "/expenses",
            "/total",
            "/category-summary",
            "/monthly-summary"
        ]
    })
expenses = []


# Add Expense
@app.route("/add", methods=["POST"])
def add_expense():
    data = request.get_json()

    expense = {
        "id": len(expenses) + 1,
        "title": data["title"],
        "amount": float(data["amount"]),
        "category": data["category"],
        "date": data.get("date", datetime.now().strftime("%Y-%m-%d"))
    }

    expenses.append(expense)

    return jsonify({
        "message": "Expense added successfully",
        "expense": expense
    })


# List Expenses
@app.route("/expenses", methods=["GET"])
def list_expenses():
    return jsonify(expenses)


# Calculate Total
@app.route("/total", methods=["GET"])
def total_expenses():
    total = sum(expense["amount"] for expense in expenses)

    return jsonify({
        "total_expense": total
    })


# Category-wise Summary
@app.route("/category-summary", methods=["GET"])
def category_summary():
    summary = defaultdict(float)

    for expense in expenses:
        summary[expense["category"]] += expense["amount"]

    return jsonify(dict(summary))


# Monthly Summary
@app.route("/monthly-summary", methods=["GET"])
def monthly_summary():
    summary = defaultdict(float)

    for expense in expenses:
        month = expense["date"][:7]
        summary[month] += expense["amount"]

    return jsonify(dict(summary))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
