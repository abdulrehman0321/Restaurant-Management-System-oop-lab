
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
