# Mini Inventory & Stock Movement System

A simple inventory management web application built with Python and Django. The system allows users to manage products, monitor stock levels, record stock movements, and view transaction history.

## Features

### Product Management
- Add new products with unique SKU.
- Organize products by category.
- Validate product price and required fields.
- View all products from the dashboard.

### Search and Filtering
- Search products by name or SKU.
- Filter products by category.
- Filter low-stock products.
- Highlight products that have reached their reorder level.

### Stock Movement
- Record Stock IN and Stock OUT transactions.
- Automatically update product stock.
- Prevent negative stock balances.
- Validate movement quantities.
- Maintain stock consistency using atomic transactions.

### Movement Ledger
- View complete stock movement history.
- Filter transactions by IN or OUT.
- Display product details, quantity, timestamp, and reference notes.

### Admin Panel
- Manage product categories.
- Manage product information.
- View stock movement records.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Django | Backend Framework |
| SQLite | Database |
| HTML5 | Frontend Structure |
| Tailwind CSS | Frontend Styling |
| Django ORM | Database Operations |
| Git & GitHub | Version Control |

## Database Models

The application contains three main models:

| Model | Description |
|---|---|
| Category | Stores product categories |
| Product | Stores product information and current stock |
| StockMovement | Stores stock IN and OUT transaction records |

### Model Relationship

```text
Category
    |
    | One-to-Many
    |
 Product
    |
    | One-to-Many
    |
StockMovement
```

## Project Structure

```text
Mini-Inventory/
├── mini_inventory/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── inventory/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── add_product.html
│   ├── stock_movement.html
│   └── movement_ledger.html
├── db.sqlite3
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/omarmawla/Mini-Inventory.git
cd Mini-Inventory
```

### 2. Create a virtual environment

```bash
python -m venv env
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\env\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source env/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an admin account

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open the application at:

http://127.0.0.1:8000/

## Application Routes

| Page | URL |
|---|---|
| Product Dashboard | `/` |
| Add Product | `/add-product/` |
| Stock Movement | `/stock-movement/` |
| Movement Ledger | `/movements/` |
| Admin Panel | `/admin/` |

## Stock Movement Logic

New products start with zero stock.

When a Stock IN transaction is recorded, the quantity is
added to the current stock.

When a Stock OUT transaction is recorded, the quantity is
deducted from the current stock.

If the requested quantity exceeds the available stock,
the transaction is rejected.

The system uses Django's `transaction.atomic()` and
`F()` expressions to maintain consistent stock balances.

## Low Stock Detection

A product is considered low stock when:

```python
current_stock <= reorder_level
```

Low-stock products are highlighted on the dashboard
to make inventory monitoring easier.

## Django Concepts Used

- Function-based views
- Django ORM
- ForeignKey relationships
- Q objects
- F expressions
- Atomic transactions
- GET and POST requests
- CSRF protection
- Django messages
- Template inheritance
- Server-side validation

## Project Purpose

This project was developed as part of the Python and
Django Web Application Development practical coursework.

The main objective is to understand database relationships,
inventory management, form handling, stock validation,
and transaction processing using Django.

## Author

**Omar Mawla**

GitHub: [omarmawla](https://github.com/omarmawla)