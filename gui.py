import tkinter as tk
from tkinter import ttk
from finance_logic import add_transaction, get_transactions, delete_transaction, update_transaction
from visualization import plot_expenses, plot_income

def run_gui():
    window = tk.Tk()
    window.title("Smart Finance Tracker")
    window.geometry("800x600")

    # --- Transaction Table (Treeview) ---
    columns = ("ID", "Date", "Category", "Amount", "Type")
    tree = ttk.Treeview(window, columns=columns, show="headings", height=15)
    tree.pack(fill="both", expand=True, pady=10)

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    # --- Refresh Function ---
    def refresh_table():
        for row in tree.get_children():
            tree.delete(row)
        for row in get_transactions():
            tree.insert("", "end", values=row)

    refresh_table()

    # --- Input Frame ---
    input_frame = tk.Frame(window)
    input_frame.pack(pady=10)

    tk.Label(input_frame, text="Date (YYYY-MM-DD):").grid(row=0, column=0, padx=5, pady=5)
    date_entry = tk.Entry(input_frame)
    date_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(input_frame, text="Category:").grid(row=1, column=0, padx=5, pady=5)
    category_entry = tk.Entry(input_frame)
    category_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(input_frame, text="Amount:").grid(row=2, column=0, padx=5, pady=5)
    amount_entry = tk.Entry(input_frame)
    amount_entry.grid(row=2, column=1, padx=5, pady=5)

    tk.Label(input_frame, text="Type (income/expense):").grid(row=3, column=0, padx=5, pady=5)
    type_entry = tk.Entry(input_frame)
    type_entry.grid(row=3, column=1, padx=5, pady=5)

    # --- Row Selection Event ---
    def on_row_select(event):
        selected = tree.selection()
        if selected:
            item = tree.item(selected[0])
            values = item["values"]
            date_entry.delete(0, tk.END)
            date_entry.insert(0, values[1])
            category_entry.delete(0, tk.END)
            category_entry.insert(0, values[2])
            amount_entry.delete(0, tk.END)
            amount_entry.insert(0, values[3])
            type_entry.delete(0, tk.END)
            type_entry.insert(0, values[4])

    tree.bind("<<TreeviewSelect>>", on_row_select)

    # --- Buttons Frame ---
    btn_frame = tk.Frame(window)
    btn_frame.pack(pady=10)

    def add_entry():
        try:
            amount = float(amount_entry.get())
        except ValueError:
            print("Amount should be a number!")
            return
        add_transaction(date_entry.get(), category_entry.get(), amount, type_entry.get())
        refresh_table()

    def delete_entry():
        selected = tree.selection()
        if selected:
            item = tree.item(selected[0])
            delete_transaction(item["values"][0])
            refresh_table()

    def update_entry():
        selected = tree.selection()
        if selected:
            item = tree.item(selected[0])
            try:
                amount = float(amount_entry.get())
            except ValueError:
                print("Amount should be a number!")
                return
            update_transaction(item["values"][0],
                               date_entry.get(), category_entry.get(),
                               amount, type_entry.get())
            refresh_table()

    tk.Button(btn_frame, text="Add Transaction", command=add_entry).grid(row=0, column=0, padx=10)
    tk.Button(btn_frame, text="Update Transaction", command=update_entry).grid(row=0, column=1, padx=10)
    tk.Button(btn_frame, text="Delete Transaction", command=delete_entry).grid(row=0, column=2, padx=10)
    tk.Button(btn_frame, text="Show Expenses Graph", command=plot_expenses).grid(row=1, column=0, padx=10, pady=10)
    tk.Button(btn_frame, text="Show Income Graph", command=plot_income).grid(row=1, column=1, padx=10, pady=10)

    window.mainloop()
