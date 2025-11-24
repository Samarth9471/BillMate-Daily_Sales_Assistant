# BillMate - Daily Sales Assistant
A comprehensive billing and inventory management system designed for small to medium retail businesses.

## 📋 Overview

BillMate is a Python-based sales assistant that streamlines daily retail operations. It provides a secure, efficient solution for managing products, processing sales, tracking inventory, and generating digital receipts. The system combines a MySQL backend with an intuitive console interface to deliver robust sales management capabilities.

## ✨ Features

### 🔐 Security & Access
- **Secure Authentication** - Password-protected access with SHA-256 encryption
- **Protected Data** - Secure database connections and transaction handling

### 📦 Inventory Management
- **Add Products** - Complete product catalog management
- **Stock Tracking** - Real-time inventory monitoring
- **Update Functionality** - Modify product details and replenish stock
- **Delete Items** - Remove products from catalog

### 🛒 Sales Processing
- **Smart Cart System** - Real-time cart management with stock validation
- **GST Calculation** - Automatic tax computation for each item
- **Digital Receipts** - Automatic generation of permanent transaction records

### 📊 Reporting & Analytics
- **Sales History** - Complete transaction tracking and reporting
- **Stock Analytics** - Inventory level monitoring
- **Transaction Records** - Permanent digital receipt storage

## 🛠 Technologies Used

### Backend
- **Python 3.x** - Core programming language
- **MySQL** - Database management system

### Python Libraries
- `mysql-connector-python` - Database connectivity
- `hashlib` - Password security encryption
- `getpass` - Secure password input handling
- `datetime` - Transaction timestamping and management

### Security
- **SHA-256** - Password hashing algorithm
- **Input Validation** - Comprehensive data integrity checks

## 🚀 Installation & Setup

### Prerequisites

Before installing BillMate, ensure you have the following installed:

- **Python 3.7** or higher
- **MySQL Server** 5.7 or higher
- **pip** (Python package manager)

### Step 1: Download Project Files

Create a project directory and download all BillMate files:

```bash
# Create project directory
mkdir BillMate
cd BillMate

# Download all Python files to this directory
# auth.py, database.py, items.py, cart.py, billing.py, main.py
```

### Step 2: Install Dependencies

Install the required Python packages:

```bash
pip install mysql-connector-python
```

### Step 3: Database Configuration

1. **Start MySQL Server**
   ```bash
   # On Windows
   net start mysql
   
   # On Linux/Mac
   sudo systemctl start mysql
   ```

2. **The application will automatically:**
   - Create the `shopdb` database
   - Generate necessary tables (`items`, `billhis`)
   - Set up proper table schemas with relationships

### Step 4: File Structure Verification

Ensure your project structure matches:

```
BillMate/
├── auth.py          # Authentication module
├── database.py      # Database connection & setup
├── items.py         # Inventory management
├── cart.py          # Shopping cart functionality
├── billing.py       # Checkout & receipt generation
├── main.py          # Main application runner
└── README.md        # This documentation
```

## 🎯 Running the Application

### Starting the Program

```bash
python main.py
```

### Initial Setup Process

1. **Security Authentication**
   ```
   ========================================
      BILLMATE SECURITY CHECK
   ========================================
   Enter Admin Password: ********
   >> Access Granted.
   ```

2. **Database Connection**
   ```
   Enter MySQL root password: ********
   ```

3. **Main Menu Access**
   ```
   ========================================
        BILLMATE MENU
   ========================================
   1. Add Item      2. List Items
   3. Delete Item   4. Update Item (New)
   5. Add to Cart   6. View Cart
   7. Checkout      8. History
   9. Exit
   >> 
   ```

## 📖 Testing Instructions

### Comprehensive Testing Guide

#### 1. Initial Setup Test

**Objective**: Verify system installation and basic functionality

**Steps**:
1. Run `python main.py`
2. Enter password: `admin123`
3. Provide MySQL root password
4. **Expected Result**: Successful login and main menu display

#### 2. Inventory Management Test

**Objective**: Test product catalog operations

**Steps**:
- **Add Items** (Option 1):
  ```
  --- ADD NEW ITEM ---
  Item Name: Apple
  Price: 50
  GST %: 5
  Initial Stock: 100
  Item Saved Successfully.
  ```

- **List Items** (Option 2):
  ```
  --- ITEM LIST ---
  ID:1 | Apple | ₹50.0 | Stock: 100
  ```

- **Update Items** (Option 4):
  - Test price updates
  - Test stock replenishment
  - Test name modifications

- **Delete Items** (Option 3):
  - Verify item removal
  - Confirm database consistency

#### 3. Sales Process Test

**Objective**: Validate complete sales workflow

**Steps**:
1. **Add to Cart** (Option 5):
   ```
   Enter Item ID: 1
   Enter Quantity: 2
   Item added to cart.
   ```

2. **View Cart** (Option 6):
   ```
   --- YOUR CART ---
   Apple x 2 = ₹105.00
   ------------------------------
   Total Payable: ₹105.00
   ```

3. **Checkout** (Option 7):
   - Verify receipt generation
   - Confirm stock reduction
   - Check sales history recording

#### 4. Security Test

**Objective**: Validate authentication system

**Steps**:
1. Enter incorrect password
2. **Expected Result**: Access denied and application exit

#### 5. Data Persistence Test

**Objective**: Verify data integrity across sessions

**Steps**:
1. Add items and process sales
2. Restart application
3. Verify:
   - Inventory remains intact
   - Sales history preserved
   - Stock levels maintained

## 🎮 Usage Guide

### Daily Operations

#### Adding New Products
1. Select **Option 1** from main menu
2. Enter product details:
   - Name: `Product Name`
   - Price: `100.00`
   - GST %: `18.0`
   - Initial Stock: `50`
3. Product becomes immediately available for sales

#### Processing Customer Sales
1. Select **Option 5** to add items to cart
2. Enter product ID and quantity
3. System automatically validates stock availability
4. Complete purchase with **Option 7**
5. Digital receipt is automatically generated

#### Inventory Management
- **View Current Stock**: Option 2 shows all inventory levels
- **Restock Items**: Use Option 4 to add more stock
- **Update Product Info**: Modify names or prices via Option 4

#### Accessing Business Reports
- **Sales History**: Option 8 displays all transactions
- **Digital Receipts**: Check generated `.txt` files in project directory
- **Stock Analytics**: Monitor inventory levels through item listing

### Sample Workflow

```
1. Add Product → 2. Verify Stock → 5. Add to Cart → 6. Review Cart → 7. Checkout
```

## 🔒 Security Features

- **SHA-256 Hashing**: Passwords are never stored in plain text
- **Secure Input**: Password input hidden during typing
- **Database Protection**: Proper credential management
- **Transaction Integrity**: ACID compliance through proper commit/rollback

## 💾 Data Storage

### Database Structure
- **Items Table**: Product catalog with stock levels
- **BillHis Table**: Complete sales transaction history

### File Storage
- **Digital Receipts**: Timestamped `.txt` files for every transaction
- **Format**: `Bill_YYYYMMDD_HHMMSS.txt`

### Sample Receipt
```
BILLMATE RECEIPT
==============================
Date: 25-11-2024 14:30:15

Apple | Qty: 2 | ₹105.00
Banana | Qty: 1 | ₹59.00
------------------------------
GRAND TOTAL: ₹164.00
==============================
```

## 🆘 Troubleshooting

### Common Issues & Solutions

#### MySQL Connection Problems
**Issue**: Cannot connect to MySQL database
**Solution**:
- Verify MySQL service is running
- Check root password accuracy
- Ensure network connectivity

```bash
# Check MySQL status
sudo systemctl status mysql

# Start MySQL service
sudo systemctl start mysql
```

#### Import Module Errors
**Issue**: Python import failures
**Solution**:
- Ensure all files are in same directory
- Verify Python version compatibility
- Reinstall mysql-connector

```bash
# Reinstall connector
pip uninstall mysql-connector-python
pip install mysql-connector-python
```

#### Stock Validation Issues
**Issue**: Cart allows over-selling
**Solution**:
- Verify initial stock values are positive integers
- Check database constraints
- Validate input data types

#### Permission Problems
**Issue**: Cannot write receipt files
**Solution**:
- Check directory write permissions
- Verify adequate disk space
- Ensure proper file paths

### Support Checklist

- [ ] MySQL server running
- [ ] Python 3.7+ installed
- [ ] All project files in same directory
- [ ] Required packages installed
- [ ] Sufficient disk space
- [ ] Write permissions in directory

## 📞 Support

For additional assistance:
1. Check MySQL server status and logs
2. Verify Python environment compatibility
3. Review generated error messages
4. Ensure all prerequisite software is properly installed

---

**BillMate** - Making daily sales management simple and efficient! 🚀
