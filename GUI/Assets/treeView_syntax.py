from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Treeview")
root.geometry("600x400")

tree = ttk.Treeview(root, columns=("ID", "Name", "Age"), show="headings")

tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")

tree.column("ID", width=100, anchor=CENTER)
tree.column("Name", width=200, anchor=CENTER)
tree.column("Age", width=100, anchor=CENTER)

tree.pack(pady=20)

tree.insert("", END, values=(1, "Sarim", 20))
tree.insert("", END, values=(2, "Ahmed", 21))
tree.insert("", END, values=(3, "Ali", 19))

def delete():
    selected = tree.selection()
    for row in selected:
        tree.delete(row)

def show():
    selected = tree.selection()
    if selected:
        print(tree.item(selected[0], "values"))

def update():
    selected = tree.selection()
    if selected:
        tree.item(selected[0], values=(4, "Updated", 22))

Button(root, text="Delete", command=delete).pack()
Button(root, text="Show", command=show).pack()
Button(root, text="Update", command=update).pack()

root.mainloop()
