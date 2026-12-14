
from .user import User


class Customer(User):

    def __init__(self, customer_id, name, email, phone):
        super().__init__(name, email)
        self.customer_id = customer_id
        self.phone = phone

    def display_info(self):
        print("Customer ID:", self.customer_id)
        print("Phone:", self.phone)
        super().display_info()
