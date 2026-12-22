from tkinter import *
from tkinter import ttk
from db_Script import conn

def Open_Customer_List():
    root = Tk()
    root.title("Treeview")

    style = ttk.Style(root)
    style.configure("Treeview", font=("Times New Roman", 15), foreground="#0D3C46", rowheight=34)
    style.configure("Treeview.Heading", font=("Times New Roman", 15, "bold"), foreground="#0D3C46")

    Label(root, text="Supplier List", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)  
    tree = ttk.Treeview(root, columns=("c_id", "c_name", "c_gender", "c_city", "c_contact_num"), show="headings")

    tree.heading("c_id", text="customer_id")
    tree.heading("c_name", text="Name")
    tree.heading("c_gender", text="Gender")
    tree.heading("c_city", text="City")
    tree.heading("c_contact_num", text="Contact Number")

    tree.column("c_id", width=120, anchor=CENTER)
    tree.column("c_name", width=150, anchor=CENTER)
    tree.column("c_gender", width=100, anchor=CENTER)
    tree.column("c_city", width=120, anchor=CENTER)
    tree.column("c_contact_num", width=160, anchor=CENTER)

    tree.grid(row=1,column=1,pady=20)

    cursor_3=conn.cursor()
    cursor_3.execute("SELECT * FROM CP_Customer_data")
    data=cursor_3.fetchall()

    for i in data:
        tree.insert("", END, values=i)
    
    Button(root, text="Exit", command=root.destroy, padx=60).grid(row=2,columnspan=3)
    root.mainloop()
