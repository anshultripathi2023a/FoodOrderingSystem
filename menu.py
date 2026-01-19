# menu.py
# Food Menu Module

def display_menu():
    menu = {
        "Pizza": 250,
        "Burger": 120,
        "Pasta": 180,
        "Sandwich": 100
    }

    print("---- FOOD MENU ----")
    for item, price in menu.items():
        print(f"{item} : ₹{price}")

if __name__ == "__main__":
    display_menu()

