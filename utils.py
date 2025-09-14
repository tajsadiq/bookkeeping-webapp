# utils.py

def calculate_trial_balance(entries):
    """
    Calculate trial balance from journal entries
    """
    accounts = {}
    for e in entries:
        accounts[e["debit_account"]] = accounts.get(e["debit_account"], 0) + e["debit_amount"]
        accounts[e["credit_account"]] = accounts.get(e["credit_account"], 0) - e["credit_amount"]
    trial_balance = [{"account": acc, "balance": bal} for acc, bal in accounts.items()]
    return trial_balance

def aggregate_revenue_expenses(entries, revenue_accounts, expense_accounts):
    """
    Aggregate totals for revenue and expense accounts
    """
    rev_totals = {}
    exp_totals = {}
    for e in entries:
        if e["credit_account"] in revenue_accounts:
            rev_totals[e["credit_account"]] = rev_totals.get(e["credit_account"], 0) + e["credit_amount"]
        if e["debit_account"] in expense_accounts:
            exp_totals[e["debit_account"]] = exp_totals.get(e["debit_account"], 0) + e["debit_amount"]
    return rev_totals, exp_totals

