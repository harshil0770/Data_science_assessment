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

def display_customer_menu():
    print("\n--- Customer Menu ---")
    print("1. View Available Fruits")
    print("2. Buy Fruits")
    print("3. Return to Main Menu")

def view_available_fruits():
    print("\n--- Available Fruits ---")
    stock = data_manager.load_stock()
    
    if not stock:
        print("Sorry, no fruits available at the moment.")
        return
        
    print(f"{'Fruit Name':<20} | {'Quantity (kg)':<15} | {'Price (per kg)':<15}")
    print("-" * 55)
    for fruit, details in stock.items():
        if details['qty'] > 0:
            print(f"{fruit.capitalize():<20} | {details['qty']:<15} | {details['price']:<15}")

def buy_fruits():
    print("\n--- Buy Fruits ---")
    stock = data_manager.load_stock()
    
    if not stock:
        print("Sorry, no fruits available to buy.")
        return
        
    view_available_fruits()
    
    while True:
        fruit_name = input("\nEnter name of the fruit you want to buy (or 'cancel' to exit): ").strip().lower()
        if fruit_name == 'cancel':
            break
            
        if fruit_name not in stock or stock[fruit_name]['qty'] <= 0:
            print("Fruit not available or out of stock.")
            continue
            
        qty_to_buy = get_int_input(f"Enter quantity of {fruit_name} you want to buy (in kg): ")
        
        if qty_to_buy <= 0:
            print("Please enter a valid amount greater than 0.")
            continue
            
        if qty_to_buy > stock[fruit_name]['qty']:
            print(f"Sorry, only {stock[fruit_name]['qty']} kg of {fruit_name} available.")
            continue
            
        # Process purchase
        amount_to_pay = qty_to_buy * stock[fruit_name]['price']
        print(f"Total Amount to pay: {amount_to_pay}")
        
        confirm = input("Confirm purchase? (y/n): ").strip().lower()
        if confirm == 'y':
            stock[fruit_name]['qty'] -= qty_to_buy
            data_manager.save_stock(stock)
            logger_manager.log_transaction(f"Customer bought {qty_to_buy}kg of {fruit_name} for {amount_to_pay}")
            print(f"Purchase successful! You bought {qty_to_buy} kg of {fruit_name}.")
        else:
            print("Purchase cancelled.")
            
        more = input("Do you want to buy more fruits? (y/n): ").strip().lower()
        if more != 'y':
            break

def run_customer_logic():
    while True:
        display_customer_menu()
        choice = get_int_input("Select an option (1-3): ")
        
        try:
            if choice == 1:
                view_available_fruits()
            elif choice == 2:
                buy_fruits()
            elif choice == 3:
                break
            else:
                print("Invalid option. Please select between 1 and 3.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Returning to customer menu.")
