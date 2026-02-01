from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, vehicle_number):
        self.vehicle_number = vehicle_number

    @abstractmethod
    def calculate_fee(self, hours):
        pass

class Car(Vehicle):
    def calculate_fee(self, hours):
        return hours * 5

class Bike(Vehicle):
    def calculate_fee(self, hours):
        return hours * 2

class ParkingLot:
    def __init__(self, total_spaces=300):
        self.total_spaces = total_spaces
        self.available_spaces = total_spaces

    def allocate_space(self):
        if self.available_spaces > 0:
            self.available_spaces -= 1
            return True
        return False

    def release_space(self):
        self.available_spaces += 1
