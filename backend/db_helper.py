import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger
from fastapi import HTTPException

logger = setup_logger('db_helper')
@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="expense_manager"
    )
    cursor = connection.cursor(dictionary=True)
    try:
        yield cursor
        connection.commit()
    finally:
        connection.close()
        cursor.close()

def fetch_expenses_for_date(expense_date):
    logger.info(f"fetch_expenses_for_date function with:{expense_date}")
    with get_db_cursor(commit=False) as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))
        expenses = cursor.fetchall()
    return expenses

def delete_by_date(expense_date):
    logger.info(f"The function delete_by_date Run with: {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("delete from expenses where expense_date = %s",(expense_date,))

# def insert_expense(expense_date,amount,category,notes):
#     logger.info(f"insert_expenses Run with {expense_date, amount, category, notes}")
#     with get_db_cursor() as cursor:
#         cursor.execute("insert into expenses(expense_date,amount,category,notes) values(%s, %s, %s, %s)",
#                        (expense_date,amount,category,notes))

def insert_expense(expense_date, amount, category, notes):
    try:
        logger.info(f"Inserting Expense called date:{expense_date}, amount: {amount}, category:{category}, Notes:{notes}")
        with get_db_cursor(commit=True) as cursor:
            cursor.execute(
                "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
                (expense_date, amount, category, notes)  # force str for safety
            )
    except Exception as e:
        logger.error(f"Insert error: {e}")
        raise Exception(f"some error {e}")




def fetch_expense_summary(start_date,end_date):
    logger.info(f"fetch_expense_summary run with: {start_date,end_date}")
    with get_db_cursor(commit=False) as cursor:
        cursor.execute('''select category,sum(amount) as total from expenses
                       where expense_date between %s and %s
                       GROUP BY category''',
                       (start_date,end_date))
        data = cursor.fetchall()
        return data

def fetch_monthly_summary():
    logger.info(f"Fetch Data By Months run with: fetch_monthly_summary Function:")
    with get_db_cursor(commit=False) as cursor:
        cursor.execute("""
                       SELECT SUM(amount) AS total, DATE_FORMAT(expense_date, "%Y-%b") AS months
                       FROM expense_manager.expenses
                       GROUP BY months
                       ORDER BY months;""")
        data = cursor.fetchall()
        return data

if __name__ == "__main__":
    print("Hello")
    # delete_by_date("2025-09-03")
    # insert_expense("2025-09-03",225,"Transport"," Rain Uber")
    expenses = fetch_expenses_for_date("2025-09-03")
    for expense in expenses:
        print(expense)
    print("All DOne Now Turn for months")
    data = fetch_monthly_summary()
    print(data)
    # print("Print aLl Records above.by today's date.")
    # summary = fetch_expense_summary("2025-08-27","2025-09-01")
    # for record in summary:
    #     print(record)
    # print("Fetch all summerised data...")
