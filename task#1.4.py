class TArray:
    def __init__(self, size=0, data=None):
        if data:
            self.data = data.copy()
        else:
            self.data = [0] * size

    def copy(self):
        return TArray(data=self.data)

    def input_data(self):
        self.data = [int(input(f"Элемент {i}: ")) for i in range(len(self.data))]

    def print(self):
        print(self.data)

    def max(self):
        return max(self.data)

    def min(self):
        return min(self.data)

    def sort(self):
        self.data.sort()

    def sum(self):
        return sum(self.data)

    def __add__(self, value):
        self.data.append(value)
        return self

    def __mul__(self, number):
        return TArray(data=[x * number for x in self.data])
