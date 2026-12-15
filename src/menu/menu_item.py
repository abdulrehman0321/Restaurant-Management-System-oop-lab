
class MenuItem:
    def __init__(self, item_id, name, price, category):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.category = category

    def display_item(self):
        print("Item ID:", self.item_id)
        print("Name:", self.name)
        print("Price:", self.price)
        print("Category:", self.category)
