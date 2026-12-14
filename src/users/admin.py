
class Admin:

    def __init__(self, admin_id, name, email, password):
        self.admin_id = admin_id
        self.name = name
        self.email = email
        self.password = password

    def login(self, email, password):
        if self.email == email and self.password == password:
            return True
        else:
            return False

    def display_info(self):
        print("Admin ID:", self.admin_id)
        print("Admin Name:", self.name)
        print("Admin Email:", self.email)
