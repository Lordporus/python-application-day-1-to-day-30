import tkinter as tk
from tkinter import messagebox
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# DataFrame to store expenses
df = pd.DataFrame(columns=["Date", "Category", "Amount"])

class ExpenseTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Expense Tracker")
        self.root.geometry("500x500")
        self.root.config(bg="lightblue")

        # Labels
        self.title_label = tk.Label(root, text="Expense Tracker", font=("Helvetica", 20), bg="lightblue", fg="darkblue")
        self.title_label.pack(pady=20)

        # Category Label and Dropdown
        self.category_label = tk.Label(root, text="Category", bg="lightblue")
        self.category_label.pack(pady=5)

        self.categories = ["Food", "Transport", "Entertainment", "Bills", "Others"]
        self.category_var = tk.StringVar()
        self.category_menu = tk.OptionMenu(root, self.category_var, *self.categories)
        self.category_menu.pack(pady=5)

        # Amount Label and Entry
        self.amount_label = tk.Label(root, text="Amount", bg="lightblue")
        self.amount_label.pack(pady=5)

        self.amount_entry = tk.Entry(root)
        self.amount_entry.pack(pady=5)

        # Add Expense Button
        self.add_button = tk.Button(root, text="Add Expense", command=self.add_expense, bg="green", fg="white")
        self.add_button.pack(pady=20)

        # Generate Summary Button
        self.summary_button = tk.Button(root, text="Generate Summary", command=self.generate_summary, bg="purple", fg="white")
        self.summary_button.pack(pady=10)

    def add_expense(self):
        category = self.category_var.get()
        amount = self.amount_entry.get()

        if not category or not amount:
            messagebox.showwarning("Input Error", "Please fill in both category and amount.")
            return

        try:
            amount = float(amount)
        except ValueError:
            messagebox.showwarning("Input Error", "Please enter a valid number for amount.")
            return

        # Add expense to the DataFrame
        date_today = datetime.now().strftime("%Y-%m-%d")
        df.loc[len(df)] = [date_today, category, amount]
        self.amount_entry.delete(0, tk.END)  # Clear the amount field

        messagebox.showinfo("Success", "Expense added successfully!")

    def generate_summary(self):
        if df.empty:
            messagebox.showwarning("No Data", "No expenses recorded yet!")
            return

        # Group by month and category
        df['Date'] = pd.to_datetime(df['Date'])
        df['Month'] = df['Date'].dt.to_period('M')
        summary = df.groupby(['Month', 'Category']).agg({"Amount": "sum"}).reset_index()

        # Plot the summary as a bar chart
        plt.figure(figsize=(10, 6))
        sns.barplot(x='Month', y='Amount', hue='Category', data=summary, palette="Set2")
        plt.title('Monthly Expense Summary')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()


# Create the main window
root = tk.Tk()
app = ExpenseTrackerApp(root)

# Run the application
root.mainloop()
