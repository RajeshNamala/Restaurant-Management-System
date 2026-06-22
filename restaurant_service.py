from models.menu import Menu
from models.order import Order
from models.payment import CashPayment, UpiPayment


class RestaurantService:
    def __init__(self):
        self.menu = [
            Menu(1, "Pasta", 550),
            Menu(2, "Pizza", 300),
            Menu(3, "Biryani", 180),
            Menu(4, "Shawarma", 140)
        ]

    def display_menu(self):
        print("\n--- Menu ---")
        for item in self.menu:
            print(item.display())

    def take_order(self):
        order = Order()

        while True:
            self.display_menu()

            choice = int(input("Enter Item ID (0 to stop): "))

            if choice == 0:
                break

            found = False

            for item in self.menu:
                if item.get_item_id() == choice:
                    order.add_item(item)
                    print(f"{item.get_item_name()} added to cart")
                    found = True
                    break

            if not found:
                print("Item not found!")

        order.show_order()
        self.make_payment(order.total)

    def make_payment(self, amount):
        print("\nChoose Payment Method")
        print("1. Cash")
        print("2. UPI")

        option = input("Enter option: ")

        match option:
            case "1":
                CashPayment().pay(amount)

            case "2":
                UpiPayment().pay(amount)

            case _:
                print("Invalid payment option")