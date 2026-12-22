from tkinter import *
import Supplier_Entry, Product_Entry, Customer_Entry
import Purchase_Entry, Sales_Entry
import Supplier_List, Product_list, Customer_List
import Stocks

r = Tk()
r.title("Celestial Perfumes")
bgc = "#FAF7F5"
r.configure(bg=bgc)

def supplier_entry():
    Supplier_Entry.open_supplier_entry()

def products_entry():
    Product_Entry.open_product_entry()

def customer_entry():
    Customer_Entry.open_customer_entry()

def purchase_entry():
    Purchase_Entry.open_purchase_entry()

def sales_entry():
    Sales_Entry.open_sales_entry()

def stock_summary():
    Stocks.open_stock()

def purchase_orders():
    print("purchase order")

def sales_orders():
    print("sales orders")

def supplier_list():
    Supplier_List.Open_Spplier_list()

def products_list():
    Product_list.Open_Product_List()

def customer_list():
    Customer_List.Open_Customer_List()

def exit_app():
    print("Exiting application...")
    r.destroy()

# Header
Label(r, text="Welcome to", font=("Times New Roman", 18, "bold"), bg=bgc, fg="#03374A").grid(row=0, column=0, columnspan=3, pady=(14, 0))
Label(r, text="Celestial Perfumes", font=("Old English Text MT", 38, "bold"), bg=bgc, fg="#03374A").grid(row=1, column=0, columnspan=3, pady=(0, 12))

gap = 10
col_font = ("Times New Roman", 16, "bold")
Label(r, text="Core Records", font=col_font, bg=bgc, fg="#03374A").grid(row=2, column=0, padx=gap, pady=(35, gap))
Label(r, text="Daily Transactions", font=col_font, bg=bgc, fg="#03374A").grid(row=2, column=1, padx=gap, pady=(35, gap))
Label(r, text="Reports & Lists", font=col_font, bg=bgc, fg="#03374A").grid(row=2, column=2, padx=gap, pady=(35, gap))

btn_font = ("Times New Roman", 14, "bold")
btn_bg = "#F0F0FF"
btn_fg = "#03374A"

# Column 1
Button(r, text="Supplier Entry", command=supplier_entry, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=3, column=0, padx=gap, pady=gap)
Button(r, text="Products Entry", command=products_entry, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=4, column=0, padx=gap, pady=gap)
Button(r, text="Customer Entry", command=customer_entry, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=5, column=0, padx=gap, pady=gap)

# Column 2
Button(r, text="Purchase Entry", command=purchase_entry, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=3, column=1, padx=gap, pady=gap)
Button(r, text="Sales Entry", command=sales_entry, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=4, column=1, padx=gap, pady=gap)

# Column 3
Button(r, text="List of Suppliers", command=supplier_list, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=3, column=2, padx=gap, pady=gap)
Button(r, text="List of Products", command=products_list, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=4, column=2, padx=gap, pady=gap)
Button(r, text="Sales Orders", command=sales_orders, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=7, column=2, padx=gap, pady=gap)
Button(r, text="Stock Summary", command=stock_summary, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=6, column=2, padx=gap, pady=gap)
# Button(r, text="Purchase Orders", command=purchase_orders, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=7, column=2, padx=gap, pady=gap)
Button(r, text="List of Customers", command=customer_list, font=btn_font, bg=btn_bg, fg=btn_fg, width=24, height=2).grid(row=5, column=2, padx=gap, pady=gap)

# Exit
Button(r, text="Exit", command=exit_app, font=btn_font, bg="#A70000", fg="#FFFFFF", width=16, height=2).grid(row=8, column=1, padx=gap, pady=gap)

r.mainloop()
