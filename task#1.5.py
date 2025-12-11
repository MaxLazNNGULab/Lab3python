class Bus:
    def __init__(self, speed=0, capacity=10, maxSpeed=120):
        self.speed = speed
        self.capacity = capacity
        self.maxSpeed = maxSpeed
        self.passengers = []
        self.seats = {i: None for i in range(1, capacity + 1)}

    @property
    def hasEmptySeats(self):
        return None in self.seats.values()

    def board(self, name):
        if len(self.passengers) < self.capacity:
            self.passengers.append(name)
            for seat in self.seats:
                if self.seats[seat] is None:
                    self.seats[seat] = name
                    break
        else:
            print("Нет свободных мест!")

    def unboard(self, name):
        if name in self.passengers:
            self.passengers.remove(name)
            for seat in self.seats:
                if self.seats[seat] == name:
                    self.seats[seat] = None
        else:
            print("Такого пассажира нет в автобусе")

    def speed_up(self, value):
        self.speed = min(self.maxSpeed, self.speed + value)

    def speed_down(self, value):
        self.speed = max(0, self.speed - value)

    def __contains__(self, name):
        return name in self.passengers

    def __iadd__(self, name):
        self.board(name)
        return self

    def __isub__(self, name):
        self.unboard(name)
        return self
