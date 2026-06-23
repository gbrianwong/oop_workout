import json
from typing import List, Tuple, Dict, Optional
from c1_vehicle import Vehicle
import c5_dunders 

class Fleet:
    def __init__(self, name: str) -> None:
        """Initializes an empty named logistics fleet repository."""
        self.name: str = name
        # Storing internally in a dictionary maps plate strings to Vehicle values
        self._vehicles: Dict[str, Vehicle] = {}

    def add(self, vehicle: Vehicle) -> None:
        """Adds unique vehicle profiles based on License Plates."""
        if vehicle.plate in self._vehicles:
            raise ValueError(f"Vehicle with plate {vehicle.plate} already exists in the fleet.")
        self._vehicles[vehicle.plate] = vehicle

    def remove(self, plate: str) -> None:
        """Removes an active vehicle profile out of rotation tracking."""
        if plate not in self._vehicles:
            key_error = KeyError(f"Plate {plate} not found within this operational fleet.")
            raise key_error
        del self._vehicles[plate]

    def find(self, plate: str) -> Optional[Vehicle]:
        """Returns matching element structures or None safely."""
        return self._vehicles.get(plate, None)

    def total_kilometres(self) -> int:
        """Sums aggregated distance counters across all operational assets."""
        return sum(v.kilometres for v in self._vehicles.values())

    def drive_all(self, km: int) -> Tuple[List[str], List[Tuple[str, str]]]:
        """Attempts to cycle every tracking vehicle through a live simulation. Returns explicit Success lists and Error/Failure Tuple tracking matrices."""
        successes: List[str] = []
        failures: List[Tuple[str, str]] = []

        for plate, vehicle in self._vehicles.items():
            try:
                vehicle.drive(km)
                successes.append(plate)
            except Exception as error_message:
                failures.append((plate, str(error_message)))

        return successes, failures

    def __len__(self) -> int:
        return len(self._vehicles)

    def __iter__(self):
        # Simply leverage standard iterator sequences for internal storage dictionaries
        return iter(self._vehicles.values())

    def __contains__(self, plate: str) -> bool:
        return plate in self._vehicles

    def __str__(self) -> str:
        return f"Fleet '{self.name}': {len(self)} vehicle(s)"

    # --- Stretch Goals ---
    def cars_only(self) -> List:
        """Filter active cars out. Isinstance is valid here because our explicit structural goal is type filtration, whereas generic behaviors (like report printing) should rely entirely on polymorphism."""
        from c3_types import Car
        return [v for v in self._vehicles.values() if isinstance(v, Car)]

    def average_kilometres(self) -> float:
        """Evaluates mean average fleet distances."""
        if not self._vehicles:
            return 0.0  
        return sum(v.kilometres for v in self._vehicles.values()) / len(self._vehicles)
    
    def save(self, path: str) -> None: 
        """
        Serializes the internal vehicle structures safely into a standard JSON file
        """
        serialized_data = {
            "name": self.name,
            "vehicles": []
        }
        
        for v in self._vehicles.values():
            v_dict = {
                "type": type(v).__name__,  # Record class name to reconstruct accurate instance types on load
                "plate": v.plate,
                "make": v.make,
                "model": v.model,
                "year": v.year,
                "kilometres": v.kilometres
            }
            
            # Save subclass-specific attributes safely if they exist
            if hasattr(v, "seats"):
                v_dict["seats"] = v.seats
            if hasattr(v, "payload_kg"):
                v_dict["payload_kg"] = v.payload_kg
            if hasattr(v, "volume_m3"):
                v_dict["volume_m3"] = v.volume_m3 
                
            serialized_data["vehicles"].append(v_dict)
            
        with open(path, "w") as f:
            json.dump(serialized_data, f, indent=4)

    @classmethod
    def load(cls, path: str) -> "Fleet": 
        """
        Loads and reconstructs structural subclasses dynamically back from disk memory
        """
        from c3_types import Car, Truck, Motorcycle, Van
        from c4_electric import ElectricCar
        
        class_map = {
            "Car": Car,
            "Truck": Truck,
            "Motorcycle": Motorcycle,
            "Van": Van,
            "ElectricCar": ElectricCar
        }
        
        with open(path, "r") as f:
            data = json.load(f)
            
        instance = cls(data["name"])
        
        for v_data in data["vehicles"]:
            v_type = v_data["type"]
            target_class = class_map[v_type]
            
            if v_type == "Car":
                obj = target_class(v_data["plate"], v_data["make"], v_data["model"], v_data["year"], seats=v_data.get("seats", 5))
            elif v_type == "Truck":
                obj = target_class(v_data["plate"], v_data["make"], v_data["model"], v_data["year"], payload_kg=v_data["payload_kg"])
            elif v_type == "Van":
                obj = target_class(v_data["plate"], v_data["make"], v_data["model"], v_data["year"], volume_m3=v_data["volume_m3"])
            elif v_type == "ElectricCar":
                obj = target_class(v_data["plate"], v_data["make"], v_data["model"], v_data["year"], battery_kwh=60.0, range_km=400.0)
            else:
                obj = target_class(v_data["plate"], v_data["make"], v_data["model"], v_data["year"])
                
            obj.kilometres = v_data["kilometres"]
            instance.add(obj)
            
        return instance

def print_summary(fleet) -> None:
    print("=== FLEET REPORT ===")
    print(f"Fleet '{fleet.name}': {len(fleet)} vehicle(s)")
    print(f"Total kilometres: {fleet.total_kilometres()}")
    print("-" * 40)
    
    for vehicle in fleet:
        print(vehicle)

    print("=" * 44)