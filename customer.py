class Customer:

    def __init__(self, name, age, phone):
        self.name = name
        self.age = age
        self.phone = phone

    def display(self):
        print("\n----- CUSTOMER DETAILS -----")
        print("Name        :", self.name)
        print("Age         :", self.age)
        print("Phone       :", self.phone)