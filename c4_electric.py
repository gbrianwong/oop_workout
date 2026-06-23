"""
Import Vehicle and FuelledVehicle
Define class ElectricCar(Vehicle)
Initializes with plate, make, model, year and add battery_kwh and range_km
Initialize self.__charge at 0.0
Define get_charge() to return the value of self.__charge
Define charge(kwh: float), raise ValueError if non-positive, if charge value + kwh exceeds __battery_kwh raise ValueError
Define drive() but calculate the energy required ((__battery_kwh * km) / __range_km), subtract charge and the energy required, if possible, call super().drive(km) then return value

"""

from c1_vehicle import Vehicle
from c3_types import FuelledVehicle

class ElectricCar(Vehicle):
    def __init__(self, plate: str, make: str, model: str, year: int, battery_kwh: float, range_km: float) -> None:
        """Initializes an electric vehicle with battery configurations."""
        super().__init__(plate, make, model, year)
        self.__battery_kwh: float = battery_kwh
        self.__range_km: float = range_km
        self.__charge: float = 0.0

    def get_charge(self) -> float:
        """Returns current charge level in kWh."""
        return self.__charge

    def charge(self, kwh: float) -> None:
        """Adds power capacity to battery pack."""
        if kwh <= 0:
            raise ValueError("Charge energy must be positive.")
        if self.__charge + kwh > self.__battery_kwh:
            raise ValueError("Battery overflow error.")
        self.__charge += kwh

    def drive(self, km: int) -> float:
        """Calculates kWh usage, depletes cell, and extends vehicle distance tracking."""
        if km <= 0:
            raise ValueError("Driving distance must be a positive integer.")
            
        energy_required = (self.__battery_kwh * km) / self.__range_km
        
        if self.__charge - energy_required < 0:
            raise ValueError("Insufficient battery charge for the intended distance.")
            
        self.__charge -= energy_required
        super().drive(km)
        return energy_required

    def describe(self) -> str:
        return f"{super().describe()}, electric car"

def drive_all(vehicles: list[Vehicle], km: int) -> list[float]:
    """
    Polymorphically runs a set distance loop across an assortment of vehicles.
    Gathers and returns energy consumption metrics as uniform floating-point figures.
    """
    energy_consumed: list[float] = []
    
    for vehicle in vehicles:
        # Every child class implementation of drive returns its energy used as a float
        used = vehicle.drive(km)
        energy_consumed.append(used)
        
    return energy_consumed

# class HybridCar(FuelledVehicle):
#     def __init__(self, plate: str, make: str, model: str, year: int, capacity: float, consumption: float, battery_kwh: float, range_km: float,) -> None:
#         super().__init__(plate, make, model, year, capacity, consumption)
#         self.battery_kwh = battery_kwh
#         self.range_km = range_km
#         self.__charge: float = 0.0

#     def get_charge(self) -> float:
#         return round(self.__charge, 2)

#     def charge(self, kwh: float) -> None:
#         if kwh <= 0:
#             raise ValueError("kwh must be a positive number")
#         if self.__charge + kwh > self.battery_kwh:
#             raise ValueError("charge would exceed battery capacity")
#         self.__charge += kwh
