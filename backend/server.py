from typing import List
from datetime import date
from fastapi import FastAPI, Body, HTTPException,APIRouter
from pydantic import BaseModel
import traceback
import db_helper  # make sure this file exposes the functions used below


class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class DateRange(BaseModel):
    start_date:date
    end_date:date

app = FastAPI(docs_url="/docs", title="Expense Tracker API")

@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expenses(expense_date: date):
    """
    Return all expenses for a given date (YYYY-MM-DD).
    """
    try:
        expenses = db_helper.fetch_expenses_for_date(expense_date)
        if expenses is None:
            raise HTTPException(status_code=500, detail="Failed to retrieve expenses from the database.")

        return expenses

    except Exception:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Failed to fetch expenses")

@app.post("/expenses/{expense_date}",status_code=201)
def add_or_update_expense(expense_date: date, expenses: List[Expense] = Body(...)):
    # Add = Body() to explicitly tell FastAPI this is request body
    db_helper.delete_by_date(expense_date)
    for expense in expenses:
        db_helper.insert_expense(expense_date, expense.amount, expense.category, expense.notes)
        print(f"Inserting -> {expense_date}, {expense.amount}, {expense.category}, {expense.notes}")
    return {"message": "Expenses updated successfully!"}

@app.post("/analytics/")
def get_analytics(date_range:DateRange):
    try:
        data = db_helper.fetch_expense_summary(date_range.start_date,date_range.end_date)
        if data is None:
            raise HTTPException(status_code=500,detail="Failed to fetch expenses")

        total = sum([row['total'] for row in data])

        breakdown = {}
        for row in data:
            percentage  = (row['total']/total)*100 if total != 0 else 0
            breakdown[row['category']] = {
                "total": row['total'],
                "percentage": percentage
            }

        return breakdown
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Server error: {e}")

@app.get("/monthanalytics/")
def get_by_moth_analytics():
    data = db_helper.fetch_monthly_summary()
    if data is None:
        raise HTTPException(status_code=500, detail="Fail to fetch Data By Months")

    return data
