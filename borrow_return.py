from library_inventory import inventory

def borrow_book(title):
    if inventory.get(title) and inventory[title]["available"]:
        inventory[title]["available"] = False
        return True
    return False

def return_book(title):
    if inventory.get(title) and not inventory[title]["available"]:
        inventory[title]["available"] = True
        return True
    return False
