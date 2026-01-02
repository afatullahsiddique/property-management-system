# dummy_data.py

from property import Property

def load_dummy_properties():
    return [
        Property("office", 2, 120, 1, "Lease", 2000),
        Property("warehouse", 1, 300, 5, "Purchase", 120000),
        Property("store", 1, 80, 0, "Both", 1500),
        Property("restaurant", 2, 150, 2, "Lease", 2500),
    ]
