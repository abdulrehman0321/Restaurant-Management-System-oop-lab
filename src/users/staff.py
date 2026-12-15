
from user import User


class Staff(User):

    def __init__(self, staff_id, name, email, role):
        super().__init__(name, email)
        self.staff_id = staff_id
        self.role = role

    def display_info(self):
        print("Staff ID:", self.staff_id)
        super().display_info()
        print("Role:", self.role)
  
