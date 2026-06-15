import tkinter as tk
from tkinter import messagebox

class Expense:
  def __init__(self,category,amount,description):
    self.category=category
    self.amount=amount
    self.description=description

class ExpenseManager:
  def __init__(self):
    self.expenses=[]
    self.load_expenses()

  def add_expense(self,expense):
    self.expenses.append(expense)
    self.save_expense()

  def display_expenses(self):
    for expense in self.expenses:
      print(
        expense.category,
        expense.amount,
        expense.description
        )

  def total_expense(self):
    total=0

    for expense in self.expenses:
      total += expense.amount
    return total
  
  def save_expense(self):
    with open("expenses.txt","w") as file:
      for expense in self.expenses:
        file.write(
          f"{expense.category},{expense.amount},{expense.description}\n"
        )

  def load_expenses(self):
    try:
      with open("expenses.txt","r") as file:
        for line in file:
          category,amount,description = line.strip().split(",")
          
          expense=Expense(category,float(amount),description)
          self.expenses.append(expense)

    except FileNotFoundError:
      print("No previous expense file found.")

  def delete_expense(self,index):
    del self.expenses[index]
    self.save_expense()

  def update_expense(self,index,category,amount,description):
    self.expenses[index].category=category
    self.expenses[index].amount=amount
    self.expenses[index].description=description

    self.save_expense()



# Tkinder

manager = ExpenseManager()

selected_index=None  #Golabal variable of store selected index(For editing)

root=tk.Tk()
root.title("Daily Expense Tracker ")
root.geometry("500x400")

tk.Label(root,text="Category").grid(row=0,column=0)
category_entry=tk.Entry(root)
category_entry.grid(row=0,column=1)

tk.Label(root,text="Amount").grid(row=1,column=0)
amount_entry=tk.Entry(root)
amount_entry.grid(row=1,column=1)

tk.Label(root,text="Description").grid(row=2,column=0)
description_entry=tk.Entry(root)
description_entry.grid(row=2,column=1)


def add_expense():
  category=category_entry.get()
  amount=amount_entry.get()
  description=description_entry.get()

  if category=="" or amount=="" or description=="":
    messagebox.showerror(
      "Error",
      "Category,Amount and Description are required"
    )
    return
  
  expense=Expense(category,float(amount),description)
  manager.add_expense(expense)
  refresh_listbox()

  category_entry.delete(0,tk.END)
  amount_entry.delete(0,tk.END)
  description_entry.delete(0,tk.END)

tk.Button(root,text="Add Expense",command=add_expense).grid(row=3,column=0)

expense_listbox=tk.Listbox(root,width=50,height=10)
expense_listbox.grid(row=4,column=0,columnspan=2)

total_label=tk.Label(root,text=f"Total Expense : 0")
total_label.grid(row=5,column=1)

def refresh_listbox():
  expense_listbox.delete(0,tk.END)

  for expense in manager.expenses:
    expense_listbox.insert(
      tk.END,
      f"{expense.category} | {expense.amount} | {expense.description}"
    )

  total_label.config(
    text=f"Total Expense : {manager.total_expense()}"
  )



def load_selected(event):
  global selected_index
  selected=expense_listbox.curselection()
  if not selected:
    return
  
  selected_index=selected[0]
  
  index=selected[0]
  expense=manager.expenses[index]

  category_entry.delete(0,tk.END)
  amount_entry.delete(0,tk.END)
  description_entry.delete(0,tk.END)

  category_entry.insert(0,expense.category)
  amount_entry.insert(0,expense.amount)
  description_entry.insert(0,expense.description)

expense_listbox.bind("<<ListboxSelect>>",load_selected)

def delete_expense():
  selected=expense_listbox.curselection()
  global selected_index

  if not selected:
    messagebox.showerror(
      "Error"
      "Select an Expense first."
    )
    return

  index=selected[0]
  manager.delete_expense(index)
  refresh_listbox()

  category_entry.delete(0,tk.END)
  amount_entry.delete(0,tk.END)
  description_entry.delete(0,tk.END)

tk.Button(root,text="Delete expense",command=delete_expense).grid(row=3,column=1)

def edit_response():
  global selected_index
  
  if selected_index is None:
    messagebox.showerror(
      "Error",
      "Select an expense first"
     )
    return
  
  category=category_entry.get()
  amount=amount_entry.get()
  description=description_entry.get()
  
  if category=="" or amount=="" or description=="":
    messagebox.showerror(
      "Error",
      "All field required"
    )
    return


  manager.update_expense(
    selected_index,
    category,
    float(amount),
    description
  )
  refresh_listbox()

  category_entry.delete(0,tk.END)
  amount_entry.delete(0,tk.END)
  description_entry.delete(0,tk.END)

tk.Button(
  root,
  text="Edit Expense",
  command=edit_response
  ).grid(row=3,column=2)

refresh_listbox()

root.mainloop()