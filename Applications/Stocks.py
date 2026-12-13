from tkinter import *

def open_stock():
    r = Tk()
    r.title("Stocks")
    r.configure(bg="#CAEDF5")
   
    Button(r, text="Show Available Stocks", font=("Times New Roman", 15, "bold"), bg= "#F3F8F9", fg="#0D3C46").grid(row=4, column=0, padx=20, pady=20)
    Button(r, text="Exit", font=("Times New Roman", 15, "bold"), bg= "#F3F8F9", fg="#0D3C46").grid(row=4, column=1, padx=20, pady=20)
    