# 🛒 Super Market POS System (Python + Tkinter + MySQL)

A **desktop-based Point of Sale (POS) system** built using **Python Tkinter** for GUI and **MySQL** for database management.  
This application is designed for small supermarkets or shops to manage items, stock, billing, and sales efficiently.

## 📌 Features

### 🧾 Billing & Sales
- Select items from dropdown (loaded from database)
- Enter quantity and generate bill
- Auto-calculates total amount
- Displays bill details in real-time
- Prints final bill inside the application

### 📦 Inventory Management
- Add new items to database
- Edit existing item price or quantity
- Delete items from inventory
- View available stock instantly

### 🧠 Smart Functions
- Auto-fill item price and quantity
- Prevents purchase if stock is insufficient
- Stock automatically updates after purchase
- Confirmation dialogs for delete and exit actions

## 🛠️ Technologies Used

| Technology | Purpose |
|----------|--------|
| Python | Core programming |
| Tkinter | GUI development |
| PyMySQL | MySQL database connectivity |
| MySQL | Backend database |

## 🗂️ Project Structure

SuperMarket_POS/ │ ├── pos.py              # Main application file ├── README.md           # Project documentation

## 🗄️ Database Structure

### Database Name

billdb

### Table Name

item

### SQL Table Creation Script

```sql
CREATE DATABASE billdb;

USE billdb;

CREATE TABLE item (
    item_name VARCHAR(100) PRIMARY KEY,
    item_price INT NOT NULL,
    item_quant INT NOT NULL
);

⚙️ Installation & Setup

1️⃣ Install Required Libraries

pip install pymysql

(Tkinter comes pre-installed with Python)

2️⃣ Configure Database

Start MySQL Server

Create database and table using the SQL script above

Update database credentials in the code if required:

pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="billdb"
)

3️⃣ Run the Application

python pos.py


🖥️ Application Screens

Main POS Window

Item selection

Quantity input

Purchase & print bill buttons


Add Item Window

Add / Edit / Delete inventory items

Auto-load existing items from database


👨‍💻 Author

Vinay Saluja
Python | Tkinter | MySQL
Beginner-friendly POS system project


📜 License

This project is for educational purposes.
You are free to modify and improve it.


⭐ If you like this project, give it a star on GitHub! ⭐