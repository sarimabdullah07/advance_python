from tkinter import *
from tkinter import ttk
from db_Script import conn

def Open_Stock_List():
    r = Tk()
    r.title("Treeview")
    r.geometry("890x700+230+18")
    r.overrideredirect(True)

    root = Frame(r)
    root.place(relx=0.5,rely=0.5,anchor=CENTER)

    style = ttk.Style(r)
    style.theme_use("clam") 
    style.configure("Treeview", font=("Times New Roman", 15),rowheight=34)
    style.configure("Treeview.Heading", font=("Times New Roman", 15, "bold"), background="#680724", foreground="white")

    Label(root, text="Available Stocks", font=("Times New Roman", 25, "bold"), fg="#0D3C46").grid(columnspan=3, padx=20, pady=5)   
    tree = ttk.Treeview(root, columns=("p_id", "p_name", "p_category", "p_price", "p_description"), show="headings")

    tree.heading("p_id", text="Product Id")
    tree.heading("p_name", text="Name")
    tree.heading("p_category", text="p_category")
    tree.heading("p_price", text="p_price")
    tree.heading("p_description", text="p_description")

    tree.column("p_id", width=100, anchor=CENTER)
    tree.column("p_name", width=150, anchor=CENTER)
    tree.column("p_category", width=110, anchor=CENTER)
    tree.column("p_price", width=120, anchor=CENTER)
    tree.column("p_description", width=260, anchor=CENTER)
    tree.grid(row=1,column=1,pady=20)

    # Fetch data from MySQL
    cursor_2=conn.cursor()
    cursor_2.execute("SELECT * FROM CP_Products_data")
    data=cursor_2.fetchall()

    # Insert data into treeview
    for i in data:
        tree.insert("", END, values=i)

    Button(root, text="Exit", command=r.destroy, padx=70, font=("Times New Roman", 15, "bold")).grid(row=2,columnspan=3)
    
    root.mainloop()
