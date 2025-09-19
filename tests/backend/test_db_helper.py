from executing.executing import assert_

from backend import db_helper

def test_fetch_expenses_for_date():
    expenses =  db_helper.fetch_expenses_for_date("2025-09-01")
    assert len(expenses) == 5
    assert expenses[0]["amount"] == 2000
    assert expenses[0]["category"] == "Furniture"
    assert expenses[0]["notes"] == "Table needed.."

def test_fetch_expenses_for_date_for_invalid_date():
    exp = db_helper.fetch_expenses_for_date("9999-09-01")
    assert len(exp) == 0

def test_fetch_expense_summary_invalid_range():
    exp1 = db_helper.fetch_expense_summary("2028-01-01","2088-01-01")
    assert len(exp1) == 0
