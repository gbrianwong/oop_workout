import c1_vehicle

def vehicle_str(self) -> str:
    return self.describe()

def vehicle_repr(self) -> str:
    """Extracts the specific runtime subclass string name cleanly"""
    class_name = type(self).__name__
    return f"{class_name}('{self.plate}', '{self.make}', '{self.model}', {self.year})"

def vehicle_eq(self, other) -> bool:
    if not isinstance(other, c1_vehicle.Vehicle):
        return False
    return self.plate == other.plate

def vehicle_hash(self) -> int:
    return hash(self.plate)

def vehicle_lt(self, other) -> bool:
    """Stretch Goal: Enables natural string sort order evaluation via plate IDs."""
    if not isinstance(other, c1_vehicle.Vehicle):
        return NotImplemented
    return self.plate < other.plate

# Apply the functional definitions dynamically back to the Base Class blueprint
c1_vehicle.Vehicle.__str__ = vehicle_str
c1_vehicle.Vehicle.__repr__ = vehicle_repr
c1_vehicle.Vehicle.__eq__ = vehicle_eq
c1_vehicle.Vehicle.__hash__ = vehicle_hash
c1_vehicle.Vehicle.__lt__ = vehicle_lt