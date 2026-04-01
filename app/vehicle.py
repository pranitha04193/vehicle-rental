class Vehicle:
    
    def __init__(self, brand, model, year, daily_rate):
        self.brand = brand
        self.model = model
        self.year = year
        self.daily_rate = daily_rate
        self.is_available = True

    
    def __str__(self):
        status = "Available" if self.is_available else "Rented"
        return f"{self.year} {self.brand} {self.model} (₹{self.daily_rate}/day) - [{status}]"