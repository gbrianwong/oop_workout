"""
Define Vehicles as a class with a starting fleet of 0
A vehicle should have an attribute for it's plate, make, model, and year, including a starting km of 0, after that increase the fleet size by 1
Define a drive function, where if the km is 0 or below raise ValueError
Define describe function where it should return a value of the vehicle's year, make, model, and plate
Define a service_due function to return a true value if the km exceeds 15,000
"""

class Vehicle:
    fleet_size = 0

    def __init__(self, plate: str, make: str, model: str, year: int):
        self.plate = plate
        self.make = make
        self.model = model
        self.year = year
        self.kilometres = 0

        Vehicle.fleet_size += 1

    def drive(self, km: int) -> None: 
        """Raises ValueError if km is zero or negative"""

        if km <= 0:
            raise ValueError("Distance must be positive.")

        self.kilometres += km

    def describe(self) -> str:
        return f"{self.year} {self.make} {self.model} ({self.plate})"

    def service_due(self) -> bool:
        """Returns true if vehicle has driven over 15,000 km"""
        return self.kilometres > 15000