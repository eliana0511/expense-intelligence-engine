import csv
from database.db import initialize_db, get_connection
from analytics.spending import spending_by_category
from analytics.utilization import calculate_utilization
from analytics.risk import assess_risk

CREDIT_LIMIT = 2000

def load_transactions():
    conn = get_connection()
    cursor = conn.cursor()

    with open("data/transactions.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cursor.execute(
                """
                INSERT INTO transactions (date, description, category, amount, card)
                VALUES (?, ?, ?, ?, ?)
                """,
                (row["date"], row["description"], row["category"], row["amount"], row["card"])
            )

    conn.commit()
    conn.close()

def generate_report():
    categories = spending_by_category()
    total_spent = sum(amount for _, amount in categories)

    utilization = calculate_utilization(total_spent, CREDIT_LIMIT)
    risk = assess_risk(utilization)

    print("\n=== EXPENSE INTELLIGENCE REPORT ===")
    print(f"Total Spent: ${total_spent:.2f}")
    print(f"Credit Utilization: {utilization:.2f}%")
    print(f"Risk Level: {risk}\n")

    print("Spending by Category:")
    for category, amount in categories:
        print(f"- {category}: ${amount:.2f}")

if __name__ == "__main__":
    initialize_db()
    generate_report()
