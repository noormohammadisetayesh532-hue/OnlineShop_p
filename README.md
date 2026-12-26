# Skincare Online Store

## About the Project
This project is a simple online skincare store developed using Python. It allows users to browse products, manage their shopping carts, and complete purchases. It also includes an administration section for managing the store.

## How to Run
1. Make sure Python 3 is installed on your computer.
2. Keep all project files in the same folder.
3. Open the terminal in the project directory.
4. Run the following command:

```bash
python main.py
```

## Project Structure

- `main.py` – Starts the application and displays the main menu.
- `admin.py` – Provides administrative functions.
- `user.py` – Handles user registration, login, and shopping.
- `shop.py` – Manages store operations and JSON data.
- `admin.json` – Stores administrator information.
- `users.json` – Contains registered user accounts.
- `products.json` – Stores product details and stock information.
- `orders.json` – Keeps purchase records.

## Main Features

### Administrator
- View available products
- Add new products
- Edit product information
- Remove products
- View registered users
- Check purchase records

### Customer
- Create a new account
- Log in to the store
- Browse available products
- Add items to the shopping cart
- Remove items from the cart
- Calculate the total price
- Confirm purchases
- View purchase history

## Data Management
The application uses JSON files to store and manage products, users, administrator details, and orders.

**Note:** This project is designed for educational purposes. passcode are stored as plain text in JSON files and should be securely hashed in real-world applications.