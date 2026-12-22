from tkinter import *
from tkinter import ttk
from db_Script import conn

def Open_Spplier_list():
    root = Tk()
    root.title("Treeview")

    style = ttk.Style(root)
    style.configure("Treeview", font=("Times New Roman", 15), foreground="#0D3C46", rowheight=34)
    style.configure("Treeview.Heading", font=("Times New Roman", 15, "bold"), foreground="#0D3C46")

    Label(root, text="Supplier List", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=2, padx=20, pady=5)
    tree = ttk.Treeview(root, columns=("sup_id", "sup_name", "sup_mobile", "sup_Email", "sup_transport_name", "sup_GSTIN"), show="headings")

    tree.heading("sup_id", text="sup_id")
    tree.heading("sup_name", text="sup_name")
    tree.heading("sup_mobile", text="sup_mobile")
    tree.heading("sup_Email", text="sup_Email")
    tree.heading("sup_transport_name", text="sup_transport_name")
    tree.heading("sup_GSTIN", text="sup_GSTIN")

    tree.column("sup_id", width=70, anchor=CENTER)
    tree.column("sup_name", width=140, anchor=CENTER)
    tree.column("sup_mobile", width=120, anchor=CENTER)
    tree.column("sup_Email", width=170, anchor=CENTER)
    tree.column("sup_transport_name", width=180, anchor=CENTER)
    tree.column("sup_GSTIN", width=170, anchor=CENTER)
    tree.grid(row=1, column=1, pady=20)

    # Fetch data from MySQL
    cursor_1 = conn.cursor()
    cursor_1.execute("SELECT * FROM CP_Supplier_data")
    data = cursor_1.fetchall()

    # Insert data into treeview
    for i in data:
        tree.insert("", END, values=i)

    Button(root, text="Exit", command=root.destroy, font=("Times New Roman", 15, "bold"), fg="#0D3C46", padx=70).grid(row=2, column=1)
    root.mainloop()
