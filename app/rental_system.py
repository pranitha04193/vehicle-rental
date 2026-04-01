import datetime

class RentalSystem:
    
    def __init__(self):
        self.inventory = []
        self.rental_history = [] 

    def add_vehicle(self, vehicle):
        self.inventory.append(vehicle)

    def get_available_vehicles(self):
        return [v for v in self.inventory if v.is_available]

    def rent_vehicle(self, selection_idx, days):
        available = self.get_available_vehicles()
        
        if not (0 <= selection_idx < len(available)):
            raise IndexError("Vehicle selection out of range.")
        if days <= 0:
            raise ValueError("Days must be a positive number.")

        target = available[selection_idx]
        target.is_available = False
        total_cost = target.daily_rate * days

        transaction = {
            "date": datetime.date.today().strftime("%Y-%m-%d"),
            "model": f"{target.brand} {target.model}",
            "days": days,
            "cost": total_cost
        }
        self.rental_history.append(transaction)
        
        return total_cost, target.model