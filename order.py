class Order:
    def __init__(self):
        self.cart = []
        self.total = 0

    def add_item(self, obj):
        self.cart.append(obj)
        self.total += obj.get_price()

    def show_order(self):
        print("\n--- Your Order ---")
        for obj in self.cart:
            print(f"{obj.get_item_name()} : ₹{obj.get_price()}")
        print(f"Total : ₹{self.total}")