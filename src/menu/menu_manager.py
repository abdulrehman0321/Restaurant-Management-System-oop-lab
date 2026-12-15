
from .menu_item import MenuItem


class MenuManager:
    def __init__(self):
        self.menu_items = []

    def add_item(self, item):
        self.menu_items.append(item)
        print("Menu item added successfully")

    def display_menu(self):
        for item in self.menu_items:
            item.display_item()

    def update_item(self, item_id, name, price, category):
        for item in self.menu_items:
            if item.item_id == item_id:
                item.name = name
                item.price = price
                item.category = category
                print("Menu item updated successfully")
                return

        print("Menu item not found")

    def delete_item(self, item_id):
        for item in self.menu_items:
            if item.item_id == item_id:
                self.menu_items.remove(item)
                print("Menu item deleted successfully")
                return

        print("Menu item not found")
