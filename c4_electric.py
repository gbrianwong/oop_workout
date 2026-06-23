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
    
class HybridCard(Vehicle):
    def __init__(self, plate: str, make: str, model: str, year: int, capacity: float, consumption: float, battery_kwh: float, range_km: float) -> None:
        """Initializes a dual-source propulsion hybrid vehicle with a fuel tank and battery."""
        super().__init__(plate, make, model, year, capacity, consumption)
        self.__battery_kwh: float = battery_kwh
        self.__range_km: float = range_km
        self.__charge: float = 0.0

    def get_charge(self) -> float:
        """Returns current battery charge level in kWh."""
        return self.__charge

    def charge(self, kwh: float) -> None:
        """Adds electrical capacity to the secondary battery pack."""
        if kwh <= 0:
            raise ValueError("Charge energy must be positive.")
        if self.__charge + kwh > self.__battery_kwh:
            raise ValueError("Battery overflow error.")
        self.__charge += kwh

    def drive(self, km: int) -> float:
        """
        Drives the hybrid vehicle.
        
        ENERGY STRATEGY DOCUMENTATION:
        This vehicle prioritizes its electrical battery charge for driving. If the 
        electrical range cannot cover the total distance, it drains the battery entirely 
        and switches seamlessly to liquid fuel consumption for the remaining distance.
        """
        if km <= 0:
            raise ValueError("Driving distance must be a positive integer.")

        # 1. Calculate maximum distance the current battery level can travel
        # formula rearranged from: charge = (battery_kwh * max_km) / range_km
        if self.__battery_kwh > 0:
            max_electric_km = (self.__charge * self.__range_km) / self.__battery_kwh
        else:
            max_electric_km = 0.0

        # 2. Determine split constraints
        if max_electric_km >= km:
            # Battery alone can handle the whole trip
            electric_km = km
            fuel_km = 0
        else:
            # Battery is depleted partway; liquid engine takes the remaining distance
            electric_km = int(max_electric_km)
            fuel_km = km - electric_km

        # 3. Pre-calculate precise energy costs for validation (Look-Ahead Rule)
        elec_needed = (self.__battery_kwh * electric_km) / self.__range_km
        fuel_needed = (fuel_km * self.consumption) / 100

        # Validate fuel tank capacity from the inherited private tank via compose methods
        if self.tank.get_level() < fuel_needed:
            raise ValueError("Insufficient combined energy sources for the entire journey.")

        # 4. Mutate states only after all validation checks clear successfully
        if elec_needed > 0:
            self.__charge -= elec_needed
            
        if fuel_needed > 0:
            self.tank.consume(fuel_needed)

        # Call the top-level base class odometer update function
        # Using base Vehicle.drive via explicit grandparent target to bypass single-fuel logic
        Vehicle.drive(self, km)

        # Return combined energy consumed (kWh used + Litres used)
        return float(elec_needed + fuel_needed)

    def describe(self) -> str:
        return f"{Vehicle.describe(self)}, hybrid car"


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