class Product:
    def __init__(self, product_id, name, price, description):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.description = description

    def __str__(self):
        return f"{self.product_id}. {self.name} - ${self.price}\n  {self.description}"

class Cart:
    def __init__(self):
        self.items = {}

    def add_to_cart(self, product, quantity=1):
        if product.product_id in self.items:
            self.items[product.product_id]['quantity'] += quantity
        else:
            self.items[product.product_id] = {'product': product, 'quantity': quantity}

    def update_quantity(self, product_id, quantity):
        if product_id in self.items:
            self.items[product_id]['quantity'] = quantity
        else:
            print("Item not in cart!")

    def view_cart(self):
        if not self.items:
            print("Your cart is empty!")
            return
        print("\nYour Cart:")
        total_price = 0
        for item in self.items.values():
            product = item['product']
            quantity = item['quantity']
            total_price += product.price * quantity
            print(f"{product.name} x{quantity} - ${product.price * quantity}")
        print(f"Total Price: ${total_price:.2f}")

    def clear_cart(self):
        self.items = {}

    def get_total_price(self):
        total_price = 0
        for item in self.items.values():
            total_price += item['product'].price * item['quantity']
        return total_price
products = [
    Product(1, 'Laptop', 1000, 'High-performance laptop with 16GB RAM and 512GB SSD.'),
    Product(2, 'Smartphone', 500, 'Latest smartphone with 6.5-inch display and 128GB storage.'),
    Product(3, 'Headphones', 150, 'Noise-cancelling headphones with 20-hour battery life.')
]

def display_products():
    print("\nAvailable Products:")
    for product in products:
        print(product)

def main():
    cart = Cart()
    while True:
        print("\nOptions:")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Update Quantity in Cart")
        print("5. Checkout")
        print("6. Clear Cart")
        print("7. Exit")
       
        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            display_products()

        elif choice == '2':
            product_id = int(input("Enter the product ID to add to cart: "))
            quantity = int(input("Enter the quantity: "))
            product = next((p for p in products if p.product_id == product_id), None)
            if product:
                cart.add_to_cart(product, quantity)
                print(f"{product.name} added to your cart.")
            else:
                print("Invalid Product ID.")

        elif choice == '3':
            cart.view_cart()

        elif choice == '4':
            product_id = int(input("Enter the product ID to update quantity: "))
            new_quantity = int(input("Enter the new quantity: "))
            cart.update_quantity(product_id, new_quantity)

        elif choice == '5':
            cart.view_cart()
            print(f"Total Price: ${cart.get_total_price():.2f}")
            confirm = input("Proceed to checkout? (yes/no): ").lower()
            if confirm == 'yes':
                print("Thank you for your purchase!")
                break

        elif choice == '6':
            cart.clear_cart()
            print("Your cart has been cleared.")

        elif choice == '7':
            print("Thank you for visiting our store!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
