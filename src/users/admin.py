

from .user import User


class Admin(User):

    def __init__(self, admin_id, name, email, password):
        super().__init__(name, email)
        self.admin_id = admin_id
        self.password = password

    def login(self, email, password):
        if self.email == email and self.password == password:
            print("Admin Login Successful")
            return True
        else:
            print("Invalid Email or Password")
            return False

    def display_info(self):
        print("Admin ID:", self.admin_id)
        super().display_info()

        self.password = password

    def login(self, email, password):
        if self.email == email and self.password == password:

            print("Admin Login Successful")
            return True
        else:
            print("Invalid Email or Password")
            return False


    def display_info(self):
        print("Admin ID:", self.admin_id)

        super().display_info()

