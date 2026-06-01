import tkinter as tk
from tkinter import messagebox
import csv

def show_stock_data():
    message = ""
    with open("Dow Jones Stocks February.csv", newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        rows = list(reader)
        stocks = [col for col in rows[0].keys() if col != "Date"]
        for stock in stocks:
            prices = [float(row[stock]) for row in rows]
            message += f"{stock}  —  High: {max(prices):.2f}  Low: {min(prices):.2f}\n"
    messagebox.showinfo("Dow Jones Stocks - February", message)

window = tk.Tk()
window.title("Dow Jones Stock Viewer")
window.geometry("300x150")

tk.Button(window, text="Show Stock High & Low Prices", command=show_stock_data).pack(expand=True)

window.mainloop()
