from models.person import Person

class Customer(Person):
    def show_role(self):
        print(f"{self.name} is a customer")