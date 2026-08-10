# Exception-Handling-using-To-Do-List
I created a program in python to create custom exceptions to handle specific error cases when working with files. it ensures that your code gracefully handle file-realted errors and provide informative error messages
# 🔴 APEX Inventory Command Center

A modern **desktop Inventory Management and Point-of-Sale (POS) application** built with **Python and CustomTkinter**.

The application provides a sleek Crimson/Black dashboard for managing products, monitoring inventory levels, processing sales, calculating inventory valuation, tracking revenue, and identifying low or out-of-stock products.

---

## 📌 Project Overview

**APEX Inventory Command Center** is a lightweight inventory management application designed for small-scale businesses, stores, and product management scenarios.

The system combines **inventory management** and **quick point-of-sale functionality** into a single desktop dashboard.

Users can:

* Add new products
* Update existing products
* Increase existing stock
* Process product sales
* Automatically calculate revenue
* Monitor total inventory units
* Calculate inventory valuation
* Identify critical/low stock
* Identify out-of-stock products
* Delete products
* View inventory in a structured dashboard

The application uses an in-memory Python dictionary for inventory storage.

---

# ✨ Features

## 📦 Inventory Management

The application allows users to add and manage products with:

* Product Name
* Category
* Price
* Quantity

Each product is stored using the following structure:

```python
{
    "Product Name": {
        "price": 99.99,
        "quantity": 10,
        "category": "Hardware"
    }
}
```

The project comes with sample inventory such as Gaming Laptop, Mechanical Keyboard, Gaming Mouse, and 4K Monitor.

---

## ➕ Add / Update Products

The **ADD / UPDATE PRODUCT** section allows users to enter:

* Product name
* Category
* Price
* Quantity

If the product already exists, the application:

1. Updates its price
2. Adds the entered quantity to existing stock
3. Updates the category

If the product does not exist, a new inventory entry is created.

### Example

Existing stock:

```text
Gaming Mouse
Quantity: 3
```

Add:

```text
Quantity: 5
```

New stock:

```text
Gaming Mouse
Quantity: 8
```

---

# 🛒 Point of Sale (POS)

The **QUICK POINT OF SALE** section allows users to sell products directly from the inventory.

The user enters:

* Product name
* Units to sell

The system checks:

1. Whether the product exists
2. Whether the requested quantity is greater than zero
3. Whether sufficient stock is available

If the sale is valid, inventory is reduced and revenue is automatically calculated.

---

# 💰 Revenue Calculation

Revenue is calculated automatically whenever a sale is processed.

The calculation is:

```text
Sale Value = Quantity Sold × Product Price
```

The calculated value is added to the total revenue:

```text
Total Revenue = Previous Revenue + Sale Value
```

The application initializes revenue at:

```python
self.total_revenue = 0.0
```

## and updates it after every successful sale.

# 📊 Inventory Analytics Dashboard

The main dashboard provides four real-time metrics:

### 1. TOTAL UNITS

Displays the total number of products currently available in inventory.

```text
Total Units = Σ Product Quantity
```

### 2. VALUATION

Displays the total monetary value of the current inventory.

```text
Inventory Valuation =
Σ (Product Price × Product Quantity)
```

### 3. REVENUE

Displays the total revenue generated from processed sales.

### 4. CRITICAL (<3)

Displays the number of products with **3 or fewer units** remaining.

These metrics are recalculated whenever the inventory changes.

---

# 🚦 Stock Status System

Every product receives a visual stock-status indicator.

The application uses three stock states:

| Quantity | Status          |
| -------: | --------------- |
|      `0` | 🔴 OUT OF STOCK |
|    `1–3` | 🟡 LOW          |
|     `4+` | 🟢 OK           |

The stock status is dynamically generated when the inventory table is rendered.

### Example

```text
Quantity = 0
→ OUT OF STOCK

Quantity = 2
→ LOW (2)

Quantity = 15
→ OK (15)
```

---

# 🗑️ Delete Products

Each inventory row contains a **DELETE** button.

## When clicked, the selected product is removed from the inventory dictionary and the dashboard is refreshed.

# 🎨 User Interface

The project uses a custom **Crimson/Black visual theme**.

The main palette contains:

```text
Background       → #0D0D0D
Panel Background → #1A1A1A
Card Background  → #242424
Primary Red      → #FF2E4C
Hover Red        → #D61A3C
Muted Red        → #3A0D14
Muted Text       → #8E8E93
White            → #FFFFFF
```

The interface is configured using CustomTkinter's dark appearance mode.

---

# 🔄 Application Workflow

```text
                    ┌──────────────────────┐
                    │      START APP       │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Initialize CustomTk  │
                    │      Interface       │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Load Initial         │
                    │ Inventory Data       │
                    └──────────┬───────────┘
                               │
                               ▼
                ┌──────────────────────────────┐
                │    INVENTORY DASHBOARD       │
                └──────────────┬───────────────┘
                               │
             ┌─────────────────┼──────────────────┐
             │                 │                  │
             ▼                 ▼                  ▼
      ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
      │ Add / Update│   │ Process Sale│   │ Delete Item │
      │ Product     │   │             │   │             │
      └──────┬──────┘   └──────┬──────┘   └──────┬──────┘
             │                 │                  │
             ▼                 ▼                  ▼
      ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
      │ Validate    │   │ Check Stock │   │ Remove From │
      │ Input       │   │ Availability│   │ Inventory   │
      └──────┬──────┘   └──────┬──────┘   └──────┬──────┘
             │                 │                  │
             ▼                 ▼                  │
      ┌─────────────┐   ┌─────────────┐           │
      │ Update      │   │ Reduce Stock│           │
      │ Inventory   │   │ + Revenue   │           │
      └──────┬──────┘   └──────┬──────┘           │
             │                 │                  │
             └─────────────────┼──────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Refresh Dashboard    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Updated Analytics &   │
                    │ Stock Status         │
                    └──────────────────────┘
```

---

# 🧠 Core Processing Workflow

## Product Addition / Update

```text
Enter Product Details
        ↓
Validate Required Fields
        ↓
Convert Price → Float
Convert Quantity → Integer
        ↓
Check Product Exists
      ↙     ↘
    YES      NO
     ↓        ↓
Update      Create
Stock       Product
     ↘       ↙
      Refresh UI
```

The application rejects negative prices and quantities.

---

## Sale Processing

```text
Enter Product Name
        ↓
Check Product Exists
        ↓
Enter Quantity
        ↓
Validate Quantity
        ↓
Check Available Stock
      ↙       ↘
 Insufficient   Available
    ↓              ↓
 Error        Reduce Stock
                   ↓
             Calculate Sale
                   ↓
             Update Revenue
                   ↓
              Refresh UI
```

The application prevents sales when the requested quantity exceeds available stock.

---

# 🏗️ Project Structure

Recommended repository structure:

```text
APEX-Inventory-Command-Center/
│
├── main.py
├── README.md
└── requirements.txt
```

### `main.py`

Contains the complete CustomTkinter application, including:

* GUI
* Inventory management
* POS functionality
* Revenue calculation
* Stock analytics
* Product deletion

### `requirements.txt`

Contains the project dependency:

```text
customtkinter
```

---

# ⚙️ Technologies Used

### Programming Language

🐍 **Python**

### GUI Framework

🖥️ **CustomTkinter**

### Data Structure

The application primarily uses a Python **dictionary** to manage inventory data.

### Programming Concepts

* Object-Oriented Programming
* Classes and Methods
* Dictionaries
* Functions
* Event-Driven Programming
* GUI Development
* Input Validation
* Exception Handling
* Inventory Management
* Point-of-Sale Logic
* Real-Time Dashboard Updates

---

# 🚀 Installation

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/APEX-Inventory-Command-Center.git
```

Navigate to the project directory:

```bash
cd APEX-Inventory-Command-Center
```

## 2. Install CustomTkinter

```bash
pip install customtkinter
```

Or:

```bash
pip install -r requirements.txt
```

## 3. Run the Application

```bash
python main.py
```

The **APEX Inventory Command Center** dashboard will launch.

---

# 🖥️ How to Use

## Step 1 — Add a Product

In **ADD / UPDATE PRODUCT**, enter:

```text
Product Name
Category
Price
Quantity
```

Click:

```text
SAVE ITEM
```

---

## Step 2 — Update Existing Stock

Enter the name of an existing product.

Enter the additional quantity.

Click:

```text
SAVE ITEM
```

The quantity will be added to the existing stock.

---

## Step 3 — Process a Sale

Under **QUICK POINT OF SALE**, enter:

```text
Product Name to Sell
Units to Sell
```

Click:

```text
PROCESS SALE
```

The application will:

* Reduce inventory
* Calculate sale value
* Update total revenue
* Refresh stock status

---

## Step 4 — Monitor Analytics

The dashboard automatically displays:

```text
TOTAL UNITS
VALUATION
REVENUE
CRITICAL (<3)
```

---

## Step 5 — Delete a Product

Click:

```text
DELETE
```

on the corresponding inventory row.

---

# 🧩 Main Components

## `CrimsonInventoryApp`

The primary application class responsible for the complete inventory system.

It initializes the window, inventory data, revenue tracking, UI panels, and dashboard.

---

## `create_sidebar()`

Creates the left-side control panel containing:

* Add/update product form
* POS form
* Status messages

---

## `create_main_content()`

Creates the right-side analytics dashboard containing:

* Inventory Analytics header
* Metric cards
* Inventory table
* Stock status
* Product actions

---

## `refresh_ui()`

Recalculates inventory statistics and re-renders the inventory table.

It calculates:

* Total units
* Inventory valuation
* Revenue
* Critical stock count

---

## `add_or_update_product()`

Handles product creation and inventory updates.

It validates the entered values, determines whether the product already exists, and either updates or creates the inventory entry.

---

## `sell_product()`

Handles the POS transaction.

It checks the product, validates the requested quantity, verifies stock availability, reduces inventory, and updates revenue.

---

## `delete_product()`

Removes a product from the inventory dictionary and refreshes the dashboard.

---

# 💾 Data Storage

Currently, the project uses an **in-memory Python dictionary**.

Example:

```python
self.inventory = {
    "Gaming Laptop": {
        "price": 1299.99,
        "quantity": 8,
        "category": "Hardware"
    }
}
```

This means inventory changes and revenue information are **not permanently stored** when the application is closed.

---

# ⚠️ Current Limitations

* No database integration
* Data is stored only in memory
* Inventory is lost after closing the application
* Revenue resets when the application restarts
* No user authentication
* No transaction history
* No invoice generation
* No product search/filter
* No sales reports
* No export functionality
* No barcode scanning

---

# 🔮 Future Improvements

The project can be expanded with:

### 💾 Database

Add:

* SQLite
* MySQL
* PostgreSQL

for permanent inventory storage.

### 👤 Authentication

Add:

* Admin login
* Employee accounts
* Role-based permissions

### 🧾 Billing

Add:

* Invoice generation
* Receipt printing
* Customer information
* Tax calculation
* Discounts

### 📊 Advanced Analytics

Add:

* Daily sales
* Monthly revenue
* Best-selling products
* Sales charts
* Profit analysis
* Inventory trends

### 🔎 Inventory Tools

Add:

* Search
* Filtering
* Sorting
* Product editing
* Category management
* Supplier management

### 📤 Data Export

Support:

* CSV
* Excel
* PDF

### 📦 Advanced Stock Management

Add:

* Minimum stock alerts
* Automatic reorder notifications
* Supplier tracking
* Purchase orders

---

# 📚 Educational Purpose

This project demonstrates how Python can be used to create a practical **Inventory Management and Point-of-Sale application** with a graphical user interface.

It is particularly useful for demonstrating:

* Python GUI programming
* Object-oriented programming
* Dictionary-based data management
* Event-driven application design
* Inventory calculations
* POS transaction logic
* Input validation
* Real-time UI updates

---

# 👨‍💻 Author

**Sourav Thakur**

MCA – Artificial Intelligence & Data Science

D. Y. Patil University, Pune

---

# 📄 License

This project is created for **educational and academic purposes**.

You are free to modify, improve, and extend the project for learning and development.

---

## ⭐ Support the Project

If you found this project useful, consider giving the repository a ⭐ **Star** on GitHub!
