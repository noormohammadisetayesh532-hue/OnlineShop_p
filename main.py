from admin import Admin
from user import User
from shop import Shop


def main():
    shop = Shop()
    admin = Admin(shop)
    user = User(shop)

    while True:
        print("\n" + "𐙚 ̊" * 10 + " Skincare_onlineshop " + "𐙚 ̊" * 10)
        print("1. Admin")
        print("2. User")
        print("3. Exit")

        choice = input("Enter your option: ").strip()

        if choice == "1":
            if admin.login():
                admin.menu()
        elif choice == "2":
            user_menu(user)
        elif choice == "3":
            print("Thank you for using our Shop!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")


def user_menu(user):
    while True:
        print("\n𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊ User Menu 𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊𐙚 ̊")
        print("1. Sign Up")
        print("2. Login")
        print("3. Back")

        choice = input("Enter your option: ").strip()
        if choice == "1":
            user.sign_up()
        elif choice == "2":
            if user.login():
                user.menu()
        elif choice == "3":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
