"""
Define class FuelTank
Initialize capacity value, if 0 or below, raise ValueError
Check __capacity value and it's __level (initialized at 0.0)
Return current level rounded to 2 decimals in a method get_level()
Return capacity as a float in a method get_capacity()
Define fill(litres: float) method to increase tank in litres and raises ValueError if it's non-positive + exceeding capacity
Define consume(litres: float) method to check if there's enough fuel to cover subtraction, raises ValueError if non-positive. Subtract litres if both conditions met. else untouched
Define method fill_to_full() to calculate the exact remaining room in the tank (capacity - level), call fill() method with the amount and return the amount added
Define percent_full() to return a value when it's fuel level as a percentage rounded to 1 decimal
"""

class FuelTank:

    def __init__(self, capacity: float) -> None:
        """Intializes a fuel tank with a set max capacity"""
        if capacity <= 0:
            raise ValueError("Capacity must be a positive number")
        self.__capacity = capacity
        self.__level: float = 0.0

    def get_level(self) -> float:
        """Return the current fuel level, rounded to two decimals."""
        return round(self.__level, 2)

    def get_capacity(self) -> float:
        return self.__capacity

    def fill(self, litres: float) -> None:
        """Add fuel to tank, vaildate before changing state"""
        if litres <= 0:
            raise ValueError("Litres must be a positive number")
        if self.__level + litres > self.__capacity:
            raise ValueError("Fill would exceed tank capacity")
        self.__level += litres

    def consume(self, litres: float) -> None:
        """Remove litres of fuel due to trips"""
        if litres <= 0:
            raise ValueError("litres must be a positive number")
        if litres > self.__level:
            raise ValueError("not enough fuel in the tank")
        self.__level -= litres

    def fill_to_full(self) -> float:
        """Top the tank up to capacity, return litres added."""
        needed = round(self.__capacity - self.__level, 2)
        if needed > 0:
            self.fill(needed)
        return needed

    def percent_full(self) -> float:
        """Fuel level as a percentage of capacity, one decimal."""
        return round(self.__level / self.__capacity * 100, 1)