
from .menu_item import MenuItem
from .menu_manager import MenuManager


manager = MenuManager()

item1 = MenuItem(1, "Burger", 500, "Fast Food")
item2 = MenuItem(2, "Pizza", 1200, "Fast Food")

manager.add_item(item1)
manager.add_item(item2)

print("\nOriginal Menu:")
manager.display_menu()

print("\nUpdating Burger:")
manager.update_item(1, "Zinger Burger", 600, "Fast Food")

print("\nUpdated Menu:")
manager.display_menu()

print("\nDeleting Pizza:")
manager.delete_item(2)

print("\nFinal Menu:")
manager.display_menu()
