from vehicle import Vehicle
from rental_system import RentalSystem
from gui import RentalGUI

def main():
    shop = RentalSystem()
    shop.add_vehicle(Vehicle("Toyota", "Camry", 2023, 4000))
    shop.add_vehicle(Vehicle("Tesla", "Model 3", 2024, 10000))
    shop.add_vehicle(Vehicle("Ford", "F-150", 2022, 7000))
    shop.add_vehicle(Vehicle("Honda", "Civic", 2022, 3500))
    shop.add_vehicle(Vehicle("BMW", "X5", 2023, 12000))
    shop.add_vehicle(Vehicle("Maruti Suzuki", "Swift", 2024, 2500))
    shop.add_vehicle(Vehicle("Mahindra", "Scorpio", 2023, 5000))
    shop.add_vehicle(Vehicle("Audi", "A4", 2024, 11000))
    shop.add_vehicle(Vehicle("Hyundai", "Creta", 2023, 4000))
    shop.add_vehicle(Vehicle("Volkswagen", "Polo", 2022, 3000))
    app = RentalGUI(shop)
    app.mainloop()


if __name__ == "__main__":
    main()

