# main.py
# Online Food Ordering System - Main File

import menu
import order
import payment
import auth

print("Welcome to Online Food Ordering System")

auth.login("admin", "admin123")
menu.display_menu()
order.place_order("Burger", 1)
payment.make_payment(120)

