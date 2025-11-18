# Item Class
# Represents a single item in the game.
class Item:
    def __init__(self, name, type_, rarity):
        # Basic item attributes
        self.name = name
        self.type = type_
        self.rarity = rarity

        # Item starts unequipped
        self.equipped = False

    def __str__(self):
        # Defines how the item appears when printed
        status = "Equipped" if self.equipped else "Unequipped"
        return f"{self.name} ({self.type}, {self.rarity}) - {status}"

    def equip(self):
        # Equip the item if not already equipped
        if not self.equipped:
            self.equipped = True
            print(f"{self.name} is now equipped.")
        else:
            print(f"{self.name} is already equipped.")

    def unequip(self):
        # Unequip the item if it is currently equipped
        if self.equipped:
            self.equipped = False
            print(f"{self.name} has been unequipped.")
        else:
            print(f"{self.name} is not currently equipped.")


# Inventory Class
class Inventory:
    def __init__(self, owner):
        self.owner = owner  # Name of the player who owns the inventory
        self.items = []  # Stores Item objects

    def add_item(self, item):
        # Add an Item object to the inventory
        self.items.append(item)
        print(f"Added '{item.name}' to {self.owner}'s inventory.")

    def find_item_by_name(self, name):
        # Search for an item by name (case-insensitive)
        for item in self.items:
            if item.name.lower() == name.lower():
                return item
        return None

    def remove_item(self, name):
        # Remove an item if it exists
        item = self.find_item_by_name(name)
        if item:
            self.items.remove(item)
            print(f"Removed '{item.name}' from {self.owner}'s inventory.")
        else:
            print(f"No item named '{name}' found in inventory.")

    def display_items(self):
        # Show all items, equipped or not
        print(f"\n{self.owner}'s Inventory:")
        if not self.items:
            print("No items in inventory.")
        else:
            for item in self.items:
                print(f"- {item}")

    def display_equipped_items(self):
        # Show only equipped items
        print(f"\n{self.owner}'s Equipped Items:")
        equipped_items = [item for item in self.items if item.equipped]

        if not equipped_items:
            print("No items are currently equipped.")
        else:
            for item in equipped_items:
                print(f"- {item}")

    def equip_item(self, name):
        # Equip a specific item
        item = self.find_item_by_name(name)
        if item:
            item.equip()
        else:
            print(f"No item named '{name}' found in inventory.")

    def unequip_item(self, name):
        # Unequip a specific item
        item = self.find_item_by_name(name)
        if item:
            item.unequip()
        else:
            print(f"No item named '{name}' found in inventory.")


# Print Menu Function
# Displays the menu options for the user.
def print_menu():
    print("\n=== Inventory Menu ===")
    print("1. View all items")
    print("2. View equipped items")
    print("3. Add new item")
    print("4. Remove item")
    print("5. Equip item")
    print("6. Unequip item")
    print("7. Exit")


# Main Program
# Contains the interactive menu loop.
# Allows the player to control their inventory.
def main():
    # Create an inventory for the player
    player_name = "Hero"
    inventory = Inventory(player_name)

    # Add some starter items
    starter_items = [
        Item("Excalibur", "Weapon", "Epic"),
        Item("Dragon Shield", "Armor", "Rare"),
        Item("Health Potion", "Potion", "Common"),
    ]

    # Add starter items to inventory
    for item in starter_items:
        inventory.add_item(item)

    # Main menu loop
    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            inventory.display_items()

        elif choice == "2":
            inventory.display_equipped_items()

        elif choice == "3":
            print("\n=== Add New Item ===")
            name = input("Item name: ").strip()
            type_ = input("Item type (e.g. Weapon, Armor, Potion): ").strip()
            rarity = input("Item rarity (Common, Rare, Epic, etc.): ").strip()

            # Validate input
            if not name or not type_ or not rarity:
                print("All fields are required. Item not added.")
            else:
                new_item = Item(name, type_, rarity)
                inventory.add_item(new_item)

        elif choice == "4":
            name = input("Enter the name of the item to remove: ").strip()
            inventory.remove_item(name)

        elif choice == "5":
            name = input("Enter the name of the item to equip: ").strip()
            inventory.equip_item(name)

        elif choice == "6":
            name = input("Enter the name of the item to unequip: ").strip()
            inventory.unequip_item(name)

        elif choice == "7":
            print("Exiting inventory. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


# Run the program
if __name__ == "__main__":
    main()
