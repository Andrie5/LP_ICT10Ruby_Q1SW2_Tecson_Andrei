from pyscript import display
# Restaurant Ordering System using Python Data Types

# String Data Type
restaurant_name = "Kotalion Kafe"
owner_name = "Andrei Tecson"

# Integer Data Type
year_since = 2010

# Float Data Type
tax_rate = 0.08

# Boolean Data Type
has_delivery = True
is_dine_in = True
is_takeout = False

# List Data Types
product_names = ["Focaccia Bread", "Pizza Margherita", "Lumpia Shanghai"]
beverages = ["Iced Tea", "Mango Shake"]

# Tuple Data Types
business_hours = ("10:00 AM", "9:00 PM")

# Dictionary Data Types
menu = {
    "Focaccia Bread": 89.99,
    "Pizza Margherita": 153.77,
    "Lumpia Shanghai": 112.00,
    "Iced Tea": 30.99,
    "Mango Shake": 70.99,
}

# Set Data Types
common_allergens = {"nuts", "dairy", "gluten"}

# Displaying restaurant information
display(restaurant_name, target="name1")
display(f"Owner: {owner_name}", target="owner")
display(f"Since: {year_since}", target="since")
display("Menu Pricelist", target="heading1")

# Displaying menu items and prices
display(product_names[0], target="prod1")
display(f"₱{menu['Focaccia Bread']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"₱{menu['Pizza Margherita']:.2f}", target="price2")

display(product_names[2], target="prod3")
display(f"₱{menu['Lumpia Shanghai']:.2f}", target="price3")

display(beverages[0], target="prod4")
display(f"₱{menu['Iced Tea']:.2f}", target="price4")

display(beverages[1], target="prod5")
display(f"₱{menu['Mango Shake']:.2f}", target="price5")

# Display additional information
display(f"Open: {business_hours[0]} - {business_hours[1]}", target="openingHours")

# Display order type
display("Dine-in Available", target="orderType")