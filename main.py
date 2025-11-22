class BMW:
    def model(self):
        return "BMW M5"

    def speed(self):
        return "Top speed: 250 km/h"

class Ferrari:
    def model(self):
        return "Ferrari F8"

    def speed(self):
        return "Top speed: 340 km/h"

def show_car_details(car):
    print(car.model())
    print(car.speed())