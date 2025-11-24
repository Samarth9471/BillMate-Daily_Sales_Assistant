from database import Database
from items import ItemManager
from cart import CartManager
from billing import BillManager
from auth import AuthManager  # Import new security module

# 1. Run Security Check First
auth = AuthManager()
if not auth.login():
    exit() # Stop program if password is wrong

# 2. Initialize Database
db = Database()

# 3. Initialize Modules
item_mgr = ItemManager(db)
cart_mgr = CartManager()
bill_mgr = BillManager(db)

def menu_header(title):
    print("\n" + "="*40)
    print(f"    {title}")
    print("="*40)

# 4. Main Loop
while True:
    menu_header("MAIN MENU")
    print("1. Add Item      2. List Items")
    print("3. Delete Item   4. Update Item (New)")  # New Option
    print("5. Buy (Cart)    6. View Cart")
    print("7. Checkout      8. History")
    print("9. Exit")
    
    choice = input(">> ").strip()

    if choice == "1":
        item_mgr.add_item()

    elif choice == "2":
        item_mgr.list_items()

    elif choice == "3":
        item_mgr.delete_item()

    elif choice == "4":
        item_mgr.update_item() # Calls the new function

    elif choice == "5":
        item_mgr.list_items()
        id_input = int(input("Enter Item ID: "))
        qty_input = int(input("Enter Quantity: "))
        
        row = item_mgr.get_single_item(id_input)
        if row:
            cart_mgr.add_to_cart(row, qty_input)
        else:
            print("Invalid Item ID")

    elif choice == "6":
        cart_mgr.show_cart()

    elif choice == "7":
        bill_mgr.checkout(cart_mgr.basket)
        cart_mgr.basket.clear()

    elif choice == "8":
        bill_mgr.view_history()

    elif choice == "9":
        print("Bye Bye!")
        break
        
    else:
        print("Invalid Option")
        
    input("\nPress Enter to continue...")
