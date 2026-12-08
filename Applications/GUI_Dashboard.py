from tkinter import *
import Supplier_Entry
import Product_Entry
import Customer_Entry

r = Tk()
r.title("Celestial Perfumes")
r.geometry("880x600")
bgc= "#FDE8D7"
r.configure(bg=bgc)

#Functions
def supplier_entry():
    print("Opening Supplier Entry...")
    Supplier_Entry.open_supplier_entry(r)

def products_entry():
    print("Opening Products Entry...")
    Product_Entry.open_product_entry(r)

def customer_entry():
    print("Opening Customer Entry...")
    Customer_Entry.open_customer_entry(r)

def purchase_entry():
    print("Opening Purchase Entry...")

def sales_entry():
    print("Opening Sales Entry...")

def stock_summary():
    print("Opening Stock Summary...")

def purchase_orders():
    print("Opening Purchase Orders...")

def sales_orders():
    print("Opening Sales Orders...")

def supplier_list():
    print("Opening List of Suppliers...")

def products_list():
    print("Opening List of Products...")

def customer_list():
    print("Opening List of Customers...")

def exit_app():
    print("Exiting application...")
    r.destroy()

# Header 
l0 = Label(r, text="Welcome to", font=("Times New Roman", 18, "bold"), bg=bgc, fg="#3B1E12")
l0.grid(row=0, column=0, columnspan=3, pady=(14, 0))

l1 = Label(r, text="Celestial Perfumes", font=("Old English Text MT", 38, "bold"), bg=bgc, fg="#2A1208")
l1.grid(row=1, column=0, columnspan=3, pady=(0, 12))

gap = 10
col_font = ("Times New Roman", 16, "bold")
Label(r, text="Core Records", font=col_font, bg=bgc, fg="#3B1E12").grid(row=2, column=0, padx=gap, pady=(35, gap))
Label(r, text="Daily Transactions", font=col_font, bg=bgc, fg="#3B1E12").grid(row=2, column=1, padx=gap, pady=(35, gap))
Label(r, text="Reports & Lists", font=col_font, bg=bgc, fg="#3B1E12").grid(row=2, column=2, padx=gap, pady=(35, gap))

btn_font = ("Times New Roman", 14, "bold")
btn_bg = "#3B1E12"
btn_fg = "#FFF3E6"      
btn_active_bg = "#592D1A"
btn_active_fg = "#FFD8B1"

btn_style = {
    "font": btn_font,
    "bg": btn_bg,
    "fg": btn_fg,
    "activebackground": btn_active_bg,
    "activeforeground": btn_active_fg,
    "width": 24,
    "height": 2,
    "bd": 2,
    "relief": "raised",
    "cursor": "hand2",
}


def make_btn(text, cmd):
    return Button(r, text=text, command=cmd, **btn_style)


#Column 1:
make_btn("Supplier Entry", supplier_entry).grid(row=3, column=0, padx=gap, pady=gap)
make_btn("Products Entry", products_entry).grid(row=4, column=0, padx=gap, pady=gap)
make_btn("Customer Entry", customer_entry).grid(row=5, column=0, padx=gap, pady=gap)

#Column 2:-
make_btn("Purchase Entry", purchase_entry).grid(row=3, column=1, padx=gap, pady=gap)
make_btn("Sales Entry", sales_entry).grid(row=4, column=1, padx=gap, pady=gap)

#Column 3:
make_btn("Stock Summary", stock_summary).grid(row=3, column=2, padx=gap, pady=gap)
make_btn("Purchase Orders", purchase_orders).grid(row=4, column=2, padx=gap, pady=gap)
make_btn("Sales Orders", sales_orders).grid(row=5, column=2, padx=gap, pady=gap)
make_btn("List of Suppliers", supplier_list).grid(row=6, column=2, padx=gap, pady=gap)
make_btn("List of Products", products_list).grid(row=7, column=2, padx=gap, pady=gap)
make_btn("List of Customers", customer_list).grid(row=8, column=2, padx=gap, pady=gap)

#Exit Button
Button(
    r,
    text="Exit",
    font=btn_font,
    bg=btn_bg,
    fg=btn_fg,
    activebackground=btn_active_bg,
    activeforeground=btn_active_fg,
    width=16,
    height=2,
    bd=2,
    relief="raised",
    cursor="hand2",
    command=exit_app,
).grid(row=9, column=2, padx=gap, pady=gap, sticky="e")

r.mainloop()