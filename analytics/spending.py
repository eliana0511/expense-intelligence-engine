from database.db import get_connection

def spending_by_category():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM transactions
        GROUP BY category
    """)

    results = cursor.fetchall()
    conn.close()
    return results
