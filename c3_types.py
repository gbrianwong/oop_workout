"""
Import class Vehicle and FuelTank
Define FuelledVehicle(Vehicle) initialized with the attributes plate, make, model, year, capacity, consumption
Call super().__init__(...) first to let the original parent set up the identity fields and odometer
Define refuel(litres: float) which calls fill() (from FuelTank) to it's tank
Define drive(km: int) to  first calculate litres needed by it's consumption multiplying by it's km and divided bt 100
Then attempt consumption by calling consume() with the previous calculation as it's argument, then call drive(km) if fuel is sufficient
If it succeeds pass the trip distance calling super().drive(km)
Define classes Car, Truck, Motorcycle, Van and adds each of them their capacity and consumption while adding their respective unique attribute
Add describe() where it returns the original value but adds it's class type and it's unique attribute
"""

from c1_vehicle import Vehicle
from c2_tank import FuelTank


class FuelledVehicle(Vehicle):
    """A Vehicle that carries its own FuelTank and a consumption rate."""

    def __init__(self, plate: str, make: str, model: str, year: int, capacity: float, consumption: float) -> None:
        super().__init__(plate, make, model, year)
        self.tank = FuelTank(capacity)
        self.consumption = consumption  # litres per 100 km

    def refuel(self, litres: float) -> None:
        self.tank.fill(litres)

    def drive(self, km: int) -> float:
        """Consume the fuel needed for km, then advance the odometer."""
        litres_needed = self.consumption * km / 100
        self.tank.consume(litres_needed)
        super().drive(km)
        return litres_needed

    def range_remaining(self) -> float:
        """Returns potential distance remaining based on current fuel levels."""
        return self.tank.get_level() / self.consumption * 100


class Car(FuelledVehicle):
    """Tank 50.0 L, consumption 6.0 L/100km."""

    def __init__(self, plate: str, make: str, model: str, year: int, seats: int = 5) -> None:
        super().__init__(plate, make, model, year, capacity=50.0, consumption=6.0)
        self.seats = seats

    def describe(self) -> str:
        return f"{super().describe()}, car, {self.seats} seats"


class Truck(FuelledVehicle):
    """Tank 200.0 L, consumption 18.0 L/100km."""

    def __init__(self, plate: str, make: str, model: str, year: int, payload_kg: int) -> None:
        super().__init__(plate, make, model, year, capacity=200.0, consumption=18.0)
        self.payload_kg = payload_kg

    def describe(self) -> str:
        return f"{super().describe()}, truck, {self.payload_kg} kg payload"


class Motorcycle(FuelledVehicle):
    """Tank 15.0 L, consumption 3.5 L/100km."""

    def __init__(self, plate: str, make: str, model: str, year: int) -> None:
        super().__init__(plate, make, model, year, capacity=15.0, consumption=3.5)

    def describe(self) -> str:
        return f"{super().describe()}, motorcycle"


class Van(FuelledVehicle):
    """Tank 75.0 L, consumption 9.0 L/100km."""

    def __init__(self, plate: str, make: str, model: str, year: int, volume_m3: float) -> None:
        super().__init__(plate, make, model, year, capacity=75.0, consumption=9.0)
        self.volume_m3 = volume_m3

    def describe(self) -> str:
        return f"{super().describe()}, van, {self.volume_m3} m3 cargo"
