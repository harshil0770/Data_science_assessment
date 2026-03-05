import customer_logic
import manager_logic
import traceback
import sys

def display_main_menu():
    print("\n" + "="*40)
    print("      WELCOME TO THE FRUIT STORE      ")
    print("="*40)
    print("1. Fruit Manager")
    print("2. Customer")
    print("3. Exit Application")
    print("="*40)

def main():
    while True:
        try:
            display_main_menu()
            choice = input("Select your role (1-3): ").strip()
            
            if choice == '1':
                manager_logic.run_manager_logic()
            elif choice == '2':
                customer_logic.run_customer_logic()
            elif choice == '3':
                print("Exiting application. Have a great day!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
        except Exception as e:
            print(f"\nOops! An unexpected error occurred: {e}")
            print(traceback.format_exc())
            print("Returning to main menu to safely continue operations.\n")

if __name__ == "__main__":
    main()
