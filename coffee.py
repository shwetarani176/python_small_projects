class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} (${self.price:.2f})"


class Order:
    def __init__(self):
        self.items = []

    def add_item(self, coffee):
        self.items.append(coffee)
        print(f'Added {coffee} to your order.')

    def total(self):
        return sum(item.price for item in self.items)

    def show_order(self):
        if not self.items:
            print("No items in your order.")
            return

        print("\nItems in your order:")
        for index, item in enumerate(self.items, 1):
            print(f'{index}. {item.name}: ${item.price:.2f}')
        print(f'Total: ${self.total():.2f}\n')

    def checkout(self):
        if not self.items:
            print("Your cart is empty.")
            return

        self.show_order()
        confirm = input("Proceed to checkout? (yes/no): ").strip().lower()

        if confirm == 'yes':
            print("Order confirmed. Thank you!")
            self.items.clear()
        else:
            print("Checkout canceled.")


# ----- Coffee Menu -----
menu = [
    Coffee("Espresso", 3.00),
    Coffee("Americano", 3.50),
    Coffee("Latte", 4.25),
    Coffee("Cappuccino", 4.00),
    Coffee("Mocha", 4.50)
]


def display_menu():
    print("\n--- Coffee Menu ---")
    for idx, coffee in enumerate(menu, 1):
        print(f"{idx}. {coffee}")
    print("-------------------")


# ----- Main Loop -----
def main():
    order = Order()

    while True:
        print("\nWhat would you like to do?")
        print("1. View Coffee Menu")
        print("2. Add Coffee to Order")
        print("3. Show Current Order")
        print("4. Checkout")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            display_menu()
        elif choice == '2':
            display_menu()
            try:
                selection = int(input("Enter coffee number to add: "))
                if 1 <= selection <= len(menu):
                    order.add_item(menu[selection - 1])
                else:
                    print("Invalid coffee number.")
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '3':
            order.show_order()
        elif choice == '4':
            order.checkout()
        elif choice == '5':
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice. Please try again.")


# Run the program
if __name__ == "__main__":
    main()
"""
Features:
View a predefined coffee menu.

Add items by selecting their number.

Show current order with total.

Confirm checkout with input.

Clear cart after checkout.

"""