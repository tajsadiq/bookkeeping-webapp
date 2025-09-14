from flask import Flask, render_template
import matplotlib.pyplot as plt
import io
import base64
from utils import calculate_trial_balance, aggregate_revenue_expenses

app = Flask(__name__)

# Sample journal entries
entries = [
    {"debit_account": "Cash", "debit_amount": 50000, "credit_account": "Capital", "credit_amount": 50000},
    {"debit_account": "Furniture", "debit_amount": 10000, "credit_account": "Cash", "credit_amount": 10000},
    {"debit_account": "Rent Expense", "debit_amount": 5000, "credit_account": "Bank", "credit_amount": 5000},
    {"debit_account": "Accounts Receivable", "debit_amount": 20000, "credit_account": "Service Revenue", "credit_amount": 20000},
    {"debit_account": "Salaries Expense", "debit_amount": 8000, "credit_account": "Cash", "credit_amount": 8000},
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/journal")
def journal():
    trial_balance = calculate_trial_balance(entries)
    return render_template("journal.html", entries=entries, trial_balance=trial_balance)

@app.route("/charts")
def charts():
    revenue_accounts = ["Service Revenue"]
    expense_accounts = ["Rent Expense", "Salaries Expense"]

    rev_totals, exp_totals = aggregate_revenue_expenses(entries, revenue_accounts, expense_accounts)

    # Revenue chart
    plt.figure(figsize=(5,3))
    plt.bar(rev_totals.keys(), rev_totals.values(), color='green')
    plt.title("Revenue")
    plt.ylabel("Amount")
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    rev_chart = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()

    # Expense chart
    plt.figure(figsize=(5,3))
    plt.bar(exp_totals.keys(), exp_totals.values(), color='red')
    plt.title("Expenses")
    plt.ylabel("Amount")
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    exp_chart = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()

    return render_template("charts.html", rev_chart=rev_chart, exp_chart=exp_chart)

@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)
