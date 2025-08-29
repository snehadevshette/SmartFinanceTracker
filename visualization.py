import matplotlib.pyplot as plt
import sqlite3

DB_NAME = "finance.db"

# ---------------- Expenses Graph ----------------
def plot_expenses():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT category, SUM(amount) FROM transactions WHERE type='expense' GROUP BY category")
    data = cursor.fetchall()
    conn.close()

    if not data:
        print("No expense data available!")
        return

    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]

    # Plot Pie + Bar together
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    # Pie Chart
    axes[0].pie(amounts, labels=categories, autopct="%1.1f%%")
    axes[0].set_title("Expenses by Category (Pie Chart)")

    # Bar Graph
    axes[1].bar(categories, amounts)
    axes[1].set_title("Expenses by Category (Bar Graph)")
    axes[1].set_xlabel("Category")
    axes[1].set_ylabel("Total Amount")

    plt.tight_layout()
    plt.show()


# ---------------- Income Graph ----------------
def plot_income():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT category, SUM(amount) FROM transactions WHERE type='income' GROUP BY category")
    data = cursor.fetchall()
    conn.close()

    if not data:
        print("No income data available!")
        return

    categories = [row[0] for row in data]
    amounts = [row[1] for row in data]

    # Plot Pie + Bar together
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    # Pie Chart
    axes[0].pie(amounts, labels=categories, autopct="%1.1f%%")
    axes[0].set_title("Income by Category (Pie Chart)")

    # Bar Graph
    axes[1].bar(categories, amounts)
    axes[1].set_title("Income by Category (Bar Graph)")
    axes[1].set_xlabel("Category")
    axes[1].set_ylabel("Total Amount")

    plt.tight_layout()
    plt.show()
