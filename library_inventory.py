inventory = {}

def add_book(title, author):
    if title not in inventory:
        inventory[title] = {"author": author, "available": True}
        return True
    return False

def remove_book(title):
    return inventory.pop(title, None) is not None

def display_inventory():
    for title, info in inventory.items():
        status = "Available" if info["available"] else "Borrowed"
        print(f"{title} by {info['author']} ({status})")
