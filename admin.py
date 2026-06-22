from models.person import Person

class Admin(Person):
    def show_role(self):
        print(f"{self.name} is an Admin")