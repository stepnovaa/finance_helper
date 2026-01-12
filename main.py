import json
import os
import matplotlib.pyplot as plt
from datetime import datetime
import tkinter as tk
from tkinter import messagebox

DATA_FILE = "data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return { "expences": [],"budgets": {}}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
    
def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent = 4, ensure_ascii = False)

#-------------------------------------------------------------------------------------

def add_expence():
    try:
        amount = float(entry_amount.get())
        category = entry_category.get()
        date = entry_date.get()

        datetime.strptime(date,"%Y-%m-%d")

        data = load_data()
        data["expenses"].append({
            "amount": amount,
            "category": category,
            "date": date
        })
        save_data(data)
        messagebox.showinfo("Успех!", "Трата добавлена.")

    except Exception:
        messagebox.showerror("Ошибка!", "Проверьте ввод данных.")

def set_budget():
    amount = float(entry_budget_amount.get())
    category = entry_budget_category.get()
    data = load_data()
    data["budgets"][category] = amount
    save_data(data)
    messagebox.showinfo("Успех!", "Бюджет установлен.")

def generate_report():
    data = load_data()
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write("Финансовый отчет\n\n")
        for exp in data["expenses"]:
            f.write(f"{exp['date']} | {exp['category']} | {exp['amount']}\n")
    
    messagebox.showinfo("Готово!", "Отчёт создан.")

def show_statistics():
    data = load_data()
    month = entry_month.get()
    stats = {}
    total = 0
    for exp in data["expenses"]:
        if exp["date"].startswith(month):
            total += exp["amount"]
            stats[exp["category"]] = stats.get(exp["category"], 0) + exp["amount"]
    if not stats:
        messagebox.showinfo("Нет данных.","За этот месяц нет трат!")
        return
    
    categories = list(stats.keys())
    amounts = list(stats.values())

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize = (14, 6))

    ax1.bar(categories, amounts, color = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', "#98D8C8", '#F7DC6F'])
    ax1.set_title(f"Траты по категориям за: {month}\nВсего: {total:.2f}", fontsize = 12, fontweight = 'bold')
    ax1.set_xlabel("Категории", fontsize = 10)
    ax1.set_ylabel("Сумма", fontsize = 10)
    ax1.tick_params(axis = 'x', rotation = 45)
    ax1.grid(axis = 'y', alpha = 0.3)

    ax2.pie(amounts, labels = categories, autopct = '%1.1f%%', startangle = 90, 
            colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', "#98D8C8", '#F7DC6F'])
    ax2.set_title(f"Распределение трат за {month}: ", fontsize = 12, fontweight = 'bold')

    plt.tight_layout()
    plt.show()

    

def show_chart():
    data = load_data()
    month = entry_month.get()
    stats = {}

    for exp in data["expenses"]:
        date = exp.get("date", "")
        if date.startswith(month):
            category = exp.get("category", "Другое")
            amount = exp.get("amount", 0)
            stats[category] = stats.get(category, 0) + amount
    
    if not stats:
        messagebox.showinfo("Нет данных!", "За этот месяц нет трат.")
        return

    categories = list(stats.keys())
    amounts = list(stats.values())

    plt.figure(figsize = (10,6))
    plt.bar(category, amount, color = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', "#98D8C8", '#F7DC6F'])
    plt.title(f"Траты по категориям за {month}", fontsize = 14, fontweight = 'bold')
    plt.xlabel("Категории:", fontsize = 12 )
    plt.ylabel("Сумма:", fontsize = 12)
    plt.xticks(rotation = 45)
    plt.grid( axis = 'y', alpha = 0.3)
    plt.tight_layout()
    plt.show()

#---------------------------------------------------------------

root = tk.Tk()
root.title("Умный финансовый помощник")
root.geometry("500x600")
tk.Label(root, text = "Добавить дату").pack()
entry_amount = tk.Entry(root)
entry_amount.pack()
entry_category = tk.Entry(root)
entry_category.pack()
entry_date = tk.Entry(root)
entry_date.insert(0,"2026-01-01")
entry_date.pack()

tk.Button(root,text = "Добавить", command = add_expence).pack()

tk.Label(root,text = "Статистика за месяц (ГГГГ-ММ)").pack()
entry_month = tk.Entry(root)
entry_month.insert(0,"2026-01")
entry_month.pack()
tk.Button(root, text = "Показать", command = show_statistics).pack()
text_output = tk.Text(root, height = 15)
text_output.pack()

tk.Button(root, text = "Показать график", command = show_chart).pack()

tk.Label(root, text = "Бюджет").pack()
entry_budget_category = tk.Entry(root)
entry_budget_category.pack()
entry_budget_amount = tk.Entry(root)
entry_budget_amount.pack()
tk.Button(root, text = "Установить бюджет", command = set_budget).pack()

tk.Button(root, text = "Создать отчёт", command = generate_report).pack()

root.mainloop()