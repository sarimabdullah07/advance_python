from tkinter import *
from tkinter import ttk
from db_Script import conn

def Open_Supplier_list():
    r = Tk()
    r.title("Treeview")
    r.geometry("890x700+230+18")
    r.overrideredirect(True)

    # Pass 'r' instead of 'root' because 'root' is created below
    style = ttk.Style(r)
    style.theme_use("clam")
    style.configure("Treeview", font=("Times New Roman", 15), rowheight=34)
    style.configure("Treeview.Heading",font=("Times New Roman", 15, "bold"),background="#680724",foreground="white")

    root = Frame(r)
    root.place(relx=0.5, rely=0.5, anchor=CENTER)

    Label(root,text="Supplier List",font=("Times New Roman", 25, "bold"),fg="#0D3C46",).grid(row=0, column=0, columnspan=2, padx=20, pady=5)

    columns = ("sup_id", "sup_name", "sup_mobile", "sup_Email", "sup_transport_name", "sup_GSTIN")
    tree = ttk.Treeview(root, columns=columns, show="headings")

    tree.heading("sup_id", text="ID")
    tree.heading("sup_name", text="Supplier Name")
    tree.heading("sup_mobile", text="Mobile")
    tree.heading("sup_Email", text="Email")
    tree.heading("sup_transport_name", text="Transport Name")
    tree.heading("sup_GSTIN", text="GSTIN")

    tree.column("sup_id", width=70, anchor=CENTER)
    tree.column("sup_name", width=140, anchor=CENTER)
    tree.column("sup_mobile", width=120, anchor=CENTER)
    tree.column("sup_Email", width=170, anchor=CENTER)
    tree.column("sup_transport_name", width=180, anchor=CENTER)
    tree.column("sup_GSTIN", width=170, anchor=CENTER)

    tree.grid(row=1, column=0, pady=20)

    cursor_1 = conn.cursor()
    cursor_1.execute("SELECT * FROM CP_Supplier_data")
    data = cursor_1.fetchall()

    for i in data:
        tree.insert("", END, values=i)

    Button(root,text="Exit",command=r.destroy,font=("Times New Roman", 15, "bold"),fg="#0D3C46",padx=70,).grid(row=2, column=0, columnspan=2)
    r.mainloop()
