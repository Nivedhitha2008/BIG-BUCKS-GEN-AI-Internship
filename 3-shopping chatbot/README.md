# Shopping Assistant Chatbot Using Python

## Introduction
A simple menu-driven chatbot that runs in the terminal. It helps users explore products, check prices, add items to a cart and view the total amount.

## Features
- View available products with their prices
- Search for a product by name
- Add products and quantities to a cart
- View the cart and total amount
- Handle invalid choices and quantities

## Technologies Used
- Python 3
- Dictionaries, loops, conditional statements, user input and string handling
- Command-line interface

## How to Run
```bash
python shopping_chatbot.py
```

## Menu
| Option | Action |
|--------|--------|
| 1 | View products |
| 2 | Search product |
| 3 | Add to cart |
| 4 | View cart |
| 5 | Exit |

## Products
| Product | Price (Rs.) |
|---------|-------------|
| Laptop | 45000 |
| Phone | 18000 |
| Headphones | 1500 |
| Notebook | 80 |
| Backpack | 900 |

## Sample Output
The menu repeats after each action; repeats are omitted here.
```text
Welcome to Shopping Chatbot!
Enter your name: Nivedhitha

Hello Nivedhitha!
How can I help you today?

1. View Products
2. Search Product
3. Add to Cart
4. View Cart
5. Exit

Enter your choice: 2
Search product: phone
Phone - Rs. 18000

Enter your choice: 3
Enter product name: headphones
Enter quantity: 2
Product added to cart!

Enter your choice: 3
Enter product name: notebook
Enter quantity: 3
Product added to cart!

Enter your choice: 4

Your Shopping Cart:
Headphones x 2 = 3000
Notebook x 3 = 240
Total Amount: Rs. 3240

Enter your choice: 5

Thank you Nivedhitha! Visit again!
```

## Conclusion
This project gives practical experience with core Python concepts.

## Future Improvements
- Graphical interface
- Database connectivity
- User accounts
- AI-based natural-language understanding