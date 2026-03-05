import data_manager
import logger_manager

def get_int_input(prompt):
    """Utility function to safely get integer input from user."""
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

def display_manager_menu():
    print("\n--- Fruit Manager Menu ---")
    print("1. Add Fruit Stock")
    print("2. View Fruit Stock")
    print("3. Update Fruit Stock")
    print("4. Return to Main Menu")

def add_fruit_stock():
    print("\n--- Add Fruit Stock ---")
    stock = data_manager.load_stock()
    
    while True:
        fruit_name = input("Enter Fruit Name: ").strip().lower()
        if not fruit_name.isalpha():
            print("Invalid fruit name. Please enter alphabetic characters only.")
            continue
        
        qty = get_int_input("Enter Quantity (in kg): ")
        if qty <= 0:
            print("Quantity must be greater than 0.")
            continue
            
        price = get_int_input("Enter Price (per kg): ")
        if price <= 0:
            print("Price must be greater than 0.")
            continue
            
        if fruit_name in stock:
            # If fruit already exists, add quantity and update price
            stock[fruit_name]['qty'] += qty
            stock[fruit_name]['price'] = price
        else:
            stock[fruit_name] = {'qty': qty, 'price': price}
            
        data_manager.save_stock(stock)
        logger_manager.log_transaction(f"Manager added stock: {qty}kg of {fruit_name} at {price}/kg")
        print("Stock successfully added!")
        
        more = input("Do you want to add more fruits? (y/n): ").strip().lower()
        if more != 'y':
            break

def view_fruit_stock():
    print("\n--- View Fruit Stock ---")
    stock = data_manager.load_stock()
    
    if not stock:
        print("Stock is empty.")
        return
        
    print(f"{'Fruit Name':<20} | {'Quantity (kg)':<15} | {'Price (per kg)':<15}")
    print("-" * 55)
    for fruit, details in stock.items():
        print(f"{fruit.capitalize():<20} | {details['qty']:<15} | {details['price']:<15}")

def update_fruit_stock():
    print("\n--- Update Fruit Stock ---")
    stock = data_manager.load_stock()
    
    if not stock:
        print("Stock is empty. Nothing to update.")
        return
        
    fruit_name = input("Enter Fruit Name to Update: ").strip().lower()
    if fruit_name not in stock:
        print("Fruit not found in stock.")
        return
        
    print(f"Current details for {fruit_name}: Qty: {stock[fruit_name]['qty']}, Price: {stock[fruit_name]['price']}")
    
    qty = get_int_input("Enter New Quantity (in kg): ")
    if qty < 0:
        print("Quantity cannot be negative.")
        return
        
    price = get_int_input("Enter New Price (per kg): ")
    if price <= 0:
        print("Price must be greater than 0.")
        return
        
    stock[fruit_name]['qty'] = qty
    stock[fruit_name]['price'] = price
    
    data_manager.save_stock(stock)
    logger_manager.log_transaction(f"Manager updated stock: {qty}kg of {fruit_name} at {price}/kg")
    print("Stock successfully updated!")

def run_manager_logic():
    while True:
        display_manager_menu()
        choice = get_int_input("Select an option (1-4): ")
        
        try:
            if choice == 1:
                add_fruit_stock()
            elif choice == 2:
                view_fruit_stock()
            elif choice == 3:
                update_fruit_stock()
            elif choice == 4:
                break
            else:
                print("Invalid option. Please select between 1 and 4.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Returning to manager menu.")
