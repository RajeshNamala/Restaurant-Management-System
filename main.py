from models.customer import Customer
from models.admin import Admin
from services.restaurant_service import RestaurantService

def main():
    customer_name = input("Enter your name: ")

    c = Customer(customer_name)
    c.show_role()

    a = Admin("Rajesh")
    a.show_role()

    r = RestaurantService()

    while True:
        print("\n1. Place Order\n2. Exit")
        choice = input("Choose option: ")

        if choice == "1":
            r.take_order()
        elif choice == "2":
            print(f"Thank you {c.name}, visit again!")
            break
        else:
            print("Invalid option")

main()
