from abc import ABC, abstractmethod


class BaseVehicle(ABC):

    @abstractmethod
    def calculate_trip_cost(self, minutes):
        pass


class KickScooter(BaseVehicle):

    def calculate_trip_cost(self, minutes):
        return 50 + 7 * minutes


class RegularBike(BaseVehicle):

    def calculate_trip_cost(self, minutes):
        return 30 * ((minutes + 29) // 30)


class ElectricBike(BaseVehicle):

    def calculate_trip_cost(self, minutes, hour):
        if 6 <= hour < 18:
            rate = 8
        elif 18 <= hour < 23:
            rate = 10
        else:
            rate = 5

        return rate * minutes
