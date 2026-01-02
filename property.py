# property.py 

class Property:
    def __init__(self, p_type, floors, square_meters, parking, available_for, cost):
        self.p_type = p_type
        self.floors = floors
        self.square_meters = square_meters
        self.parking = parking
        self.available_for = available_for
        self.cost = cost

    def __str__(self):
        return (
            f"Type: {self.p_type}, Floors: {self.floors}, "
            f"Size: {self.square_meters} sqm, Parking: {self.parking}, "
            f"Available for: {self.available_for}, Cost: £{self.cost}"
        )