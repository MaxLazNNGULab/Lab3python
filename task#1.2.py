import random

class IntList:
    def __init__(self, size):
        self.size = size
        self.data = [0] * size

    def InputData(self):
        self.data = [int(input(f"Введите элемент {i}: ")) for i in range(self.size)]

    def InputDataRandom(self, low=0, high=100):
        self.data = [random.randint(low, high) for _ in range(self.size)]

    def print(self):
        print(self.data)

    def FindValue(self, value):
        return [i for i, v in enumerate(self.data) if v == value]

    def DelValue(self, value):
        self.data = [v for v in self.data if v != value]

    def FindMax(self):
        return max(self.data)

    def __add__(self, other):
        if len(self.data) != len(other.data):
            raise ValueError("Списки должны быть одинаковой длины!")
        return IntList(len(self.data))._from_list(
            [self.data[i] + other.data[i] for i in range(len(self.data))]
        )

    def _from_list(self, lst):
        self.data = lst
        return self
