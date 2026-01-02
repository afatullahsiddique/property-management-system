# data_store.py
from property import Property
from dummy_data import load_dummy_properties
from utils_persistent import load_json, save_json

PROPERTIES_FILE = "properties.json"

# Load properties from file or dummy data
properties_data = load_json(PROPERTIES_FILE, [])
if not properties_data:
    # Convert dummy properties to dicts
    properties_data = [p.__dict__ for p in load_dummy_properties()]
    save_json(PROPERTIES_FILE, properties_data)

# Convert dicts to Property objects
properties = [Property(**p) for p in properties_data]

def add_property():
    print("\n--- Add New Property ---")
    while True:
        p_type = input("Type (store/warehouse/restaurant/office/other): ").lower()
        if p_type in ["store", "warehouse", "restaurant", "office", "other"]:
            break
        print("Invalid type, try again.")

    while True:
        try:
            floors = int(input("Floors (1-4): "))
            if 1 <= floors <= 4:
                break
        except ValueError:
            pass
        print("Invalid number of floors, must be 1-4.")

    while True:
        try:
            square_meters = float(input("Square meters: "))
            if square_meters > 0:
                break
        except ValueError:
            pass
        print("Invalid value.")

    while True:
        try:
            parking = int(input("Parking spaces available: "))
            if parking >= 0:
                break
        except ValueError:
            pass
        print("Invalid number.")

    while True:
        available_for = input("Available for (Lease/Purchase/Both): ").capitalize()
        if available_for in ["Lease", "Purchase", "Both"]:
            break
        print("Invalid option.")

    while True:
        try:
            cost = float(input("Cost (£): "))
            if cost >= 0:
                break
        except ValueError:
            pass
        print("Invalid value.")

    new_property = Property(p_type, floors, square_meters, parking, available_for, cost)
    properties.append(new_property)

    # Save to file
    save_json(PROPERTIES_FILE, [p.__dict__ for p in properties])
    print("Property added successfully!\n")

def view_all_properties():
    print("\n--- All Properties ---")
    if not properties:
        print("No properties available.\n")
        return
    for i, prop in enumerate(properties, start=1):
        print(f"{i}. {prop}")
    print()
