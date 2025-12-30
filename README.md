# Product Management System 

## Overview
A simple **Python-based CLI application** to manage products such as **Food** and **Medicine**.  
This project demonstrates **OOP concepts, exception handling, file persistence (JSON), and modular design**.

---

## Features
- Add new products (Food / Medicine)
- View products by type or all products
- Search products by code
- Update product details
- Delete products
- Persistent storage using `products.json`

---

## Project Structure
├── manager.py         # ProductManager class (CRUD operations, JSON persistence)
├── models.py          # Product base class + FoodProduct & MedicineProduct
├── main.py            # CLI entry point with menu-driven interface
├── products.json      # Data file (auto-created on first run)
├── README.md          # Project documentation
└── .gitignore        # Git ignore rules

---

## Installation & Usage

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/product-management-system.git
   cd product-management-system

2. **Run the program**
    python main.py

3. Follow the menu prompts to add, view, update, search, or delete products.

**Example Run**
--- Product Management System ---
1. Add Product
2. View Food
3. View Medicine
4. View All Products
5. Search Product
6. Update Product
7. Delete Product
8. EXIT

## Future Improvements
Add unit tests for reliability
Support more product categories
Integrate with a database (SQLite/PostgreSQL)
Build a GUI or web interface using Django/Flask