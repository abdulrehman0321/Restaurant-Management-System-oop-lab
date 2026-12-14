
class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_info(self):
        print("Name:", self.name)
        print("Email:", self.email)
