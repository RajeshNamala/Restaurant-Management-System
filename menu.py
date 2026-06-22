class Menu:
    def __init__(self, item_id, item_name, price):
        self.__item_id = item_id
        self.__item_name = item_name
        self.__price = price

    def get_item_id(self):
        return self.__item_id

    def get_item_name(self):
        return self.__item_name

    def get_price(self):
        return self.__price

    def display(self):
        return f"{self.__item_id}. {self.__item_name} - ₹{self.__price}"