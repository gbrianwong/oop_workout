from c3_types import Car, Truck, Motorcycle
from c4_electric import ElectricCar
from c6_fleet import Fleet, print_summary

def main() -> None:
    fleet = Fleet("Main")
    
    fleet.add(Car("B-1", "Toyota", "Yaris", 2023, seats=5))
    fleet.add(Truck("B-2", "MAN", "TGX", 2021, payload_kg=18000))
    fleet.add(Motorcycle("B-3", "Yamaha", "MT-07", 2024))
    fleet.add(ElectricCar("B-4", "Tesla", "Model 3", 2024, battery_kwh=60.0, range_km=400))
    
    fleet.find("B-1").refuel(5.0)
    fleet.find("B-2").refuel(5.0)
    fleet.find("B-3").refuel(0.3)
    fleet.find("B-4").charge(20.0)
    
    successes, failures = fleet.drive_all(10)
    
    for failed_item in failures:
        failed_plate = failed_item[0]  
        fleet.remove(failed_plate)     

    print_summary(fleet)

if __name__ == "__main__":
    main()