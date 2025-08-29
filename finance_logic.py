import sqlite3

def connect_db():
    return sqlite3.connect("finance.db")

def add_transaction(date, category, amount, type_):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO transactions (date, category, amount, type) VALUES (?, ?, ?, ?)",
                   (date, category, amount, type_))
    conn.commit()
    conn.close()

def get_transactions():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    conn.close()
    return rows

# 🔥 नया function: Delete
def delete_transaction(transaction_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM transactions WHERE id=?", (transaction_id,))
    conn.commit()
    conn.close()

# 🔥 नया function: Update
def update_transaction(transaction_id, date, category, amount, type_):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE transactions 
        SET date=?, category=?, amount=?, type=? 
        WHERE id=?
    """, (date, category, amount, type_, transaction_id))
    conn.commit()
    conn.close()
