# 🌸 Celestial Perfumes — Inventory & Sales Management System

This directory contains the Python (Tkinter) frontend GUI and core architecture for the Celestial Perfumes management system.

# 📁 Structure
advance_python/Application/
├── GUI_Dashboard.py   # Main Tkinter dashboard and navigation hub
├── Road Map.png       # Database ER diagram and schema roadmap
└── README.md          # Project documentation

# 🖥️ GUI Dashboard (GUI_Dashboard.py)
A vintage-styled Tkinter desktop control panel organized into three functional pillars:
• Core Records (Master Data): Manage Supplier, Product, and Customer profiles.
• Daily Transactions: Record inventory purchases and customer sales.
• Reports & Lists: View real-time stock summaries, transaction logs, and master lists.

# 🗺️ Database Architecture (Road Map.png)
The relational schema comprises:
• Suppliers: sid (PK), s_name, phone_num, email
• Products: pid (PK), p_name, p_price
• Customers: cid (PK), c_name, city, Total_bill ($\text{Total\_bill} = \text{SALES\_QTY} \times \text{p\_price}$)
• Purchase Order: Pur_id (PK), sid (FK), pid (FK), QTY, pur_date
• Sales Order: Sales_id (PK), pid (FK), cid (FK), SALES_QTY, SALES_Date
• Stocks: Stk_id (PK), pid (FK), sid (FK), QTY (FK), STK_QTY ($\text{STK\_QTY} = \text{QTY} - \text{SALES\_QTY}$)

# 🚀 How to Run
1. Ensure Python 3.x with standard Tkinter is installed.
2. Clone the repository and navigate to the application directory:
   git clone <your-repo-url>
   cd advance_python/Application
3. Run the dashboard:
   python GUI_Dashboard.py

🔮 Future Enhancements
[ ] Link GUI buttons to interactive form windows (Toplevel).
[ ] Integrate an SQLite/MySQL backend based on the database schema.
[ ] Implement automated stock tracking and billing logic.
