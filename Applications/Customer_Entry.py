from tkinter import *

def open_customer_entry():
    r = Tk()
    r.title("Customer Entry")
    r.configure(bg="#CAEDF5")

    gender_var = StringVar(value="Male")
   
    Label(r, text="Customer Entry", font=("Times New Roman", 25, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(columnspan=2, padx=20)
    
    Label(r, text="Enter Customer Name: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=1, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46").grid(row=1, column=1, padx=(10,10), pady=10)

    Label(r, text="Select Gender: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=2, column=0, padx=(0,20), pady=10, sticky=W)
    
    Radiobutton(r, text="Male", variable=gender_var, value="Male",
            font=("Times New Roman", 15, "bold"), bg="#CAEDF5", fg="#0D3C46").grid(row=3, column=0, padx=(30,0), sticky=W)
    
    Radiobutton(r, text="Female", variable=gender_var, value="Female",
            font=("Times New Roman", 15, "bold"), bg="#CAEDF5", fg="#0D3C46").grid(row=3, column=0, padx= (150,0))
    
    Radiobutton(r, text="Prefer not to say", variable=gender_var, value="Prefer not to say",
            font=("Times New Roman", 15, "bold"), bg="#CAEDF5", fg="#0D3C46").grid(row=3, column=1)
    
    Label(r, text="Enter Mobile Number: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=5, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46").grid(row=5, column=1, padx=(10,10), pady=10)

    Label(r, text="Enter Customer City: ", font=("Times New Roman", 15, "bold"), bg= "#CAEDF5", fg="#0D3C46").grid(row=4, column=0, padx=(0,20), pady=10, sticky=W)
    Entry(r, font=("Times New Roman", 15), fg="#0D3C46").grid(row=4, column=1, padx=(10,10), pady=10)

    Button(r, text="Show Bill", font=("Times New Roman", 15, "bold"), bg= "#F3F8F9", fg="#0D3C46").grid(row=6, column=0, padx=20, pady=20)
    Button(r, text="Submit", font=("Times New Roman", 15, "bold"), bg= "#F3F8F9", fg="#0D3C46").grid(row=6, column=1, padx=20, pady=20)