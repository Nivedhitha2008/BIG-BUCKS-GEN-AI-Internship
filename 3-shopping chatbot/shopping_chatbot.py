products = {"laptop": 45000, "phone": 18000, "headphones": 1500,
            "notebook": 80, "backpack": 900}
cart = {}

print("Welcome to Shopping Chatbot!")
user_name = input("Enter your name: ")
print("\nHello", user_name + "!")
print("How can I help you today?")

while True:
    print("\n1. View Products\n2. Search Product\n3. Add to Cart\n4. View Cart\n5. Exit")
    choice = input("\nEnter your choice: ")

    if choice == "1":
        print("\nAvailable Products:")
        for item, price in products.items():
            print(item.title(), "- Rs.", price)
    elif choice == "2":
        item = input("Search product: ").lower().strip()
        if item in products:
            print(item.title(), "- Rs.", products[item])
        else:
            print("Product not found!")
    elif choice == "3":
        item = input("Enter product name: ").lower().strip()
        if item not in products:
            print("Product not found!")
            continue
        try:
            qty = int(input("Enter quantity: "))
        except ValueError:
            qty = 0
        if qty > 0:
            cart[item] = cart.get(item, 0) + qty
            print("Product added to cart!")
        else:
            print("Invalid quantity!")
    elif choice == "4":
        print("\nYour Shopping Cart:")
        if not cart:
            print("Your cart is empty.")
        else:
            total = 0
            for item, qty in cart.items():
                cost = products[item] * qty
                print(item.title(), "x", qty, "=", cost)
                total += cost
            print("Total Amount: Rs.", total)
    elif choice == "5":
        print("\nThank you", user_name + "! Visit again!")
        break
    else:
        print("Invalid choice. Please try again.")
