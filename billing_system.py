def display_menu(menu_items):
    """Displays the available items and their prices in INR."""
    print("\n--- RESTAURANT MENU ---")
    for item, price in menu_items.items():
        # Updated symbol to ₹ and spacing
        print(f"{item:<15}: ₹{price:.2f}")
    print("-" * 23)

def take_order(menu_items):
    """Loops to accept user input until they are done."""
    current_order = []
    
    while True:
        choice = input("Enter item name (or type 'done' to finish): ").title()
        
        if choice == 'Done':
            break
        elif choice in menu_items:
            current_order.append(choice)
            print(f"Added {choice} to order.")
        else:
            print("Sorry, that item is not on the menu.")
            
    return current_order

def generate_bill(order_list, menu_items):
    """Calculates the total and prints the final receipt."""
    print("\n--- FINAL RECEIPT ---")
    total = 0
    
    if not order_list:
        print("No items ordered.")
        return

    for item in order_list:
        price = menu_items[item]
        total += price
        # Updated symbol to ₹
        print(f"{item:<15}: ₹{price:.2f}")
        
    print("-" * 23)
    # Updated symbol to ₹
    print(f"{'TOTAL':<15}: ₹{total:.2f}")
    print("Thank you for dining with us!")

def main():
    # 1. Define the Menu (Updated prices for INR context)
    menu = {
        "Burger": 149.00,
        "Pizza": 399.00,
        "Soda": 60.00,
        "Salad": 120.00,
        "Fries": 99.00
    }

    # 2. Call the functions
    display_menu(menu)
    customer_order = take_order(menu)
    generate_bill(customer_order, menu)

if __name__ == "__main__":
    main()