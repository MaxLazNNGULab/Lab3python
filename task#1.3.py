class Student:
    def __init__(self, name="Ivan", age=18, groupNumber="10A"):
        self.name = name
        self.age = age
        self.groupNumber = groupNumber

    def getName(self):
        return self.name

    def getAge(self):
        return self.age

    def getGroupNumber(self):
        return self.groupNumber

    def setNameAge(self, name, age):
        self.name = name
        self.age = age

    def setGroupNumber(self, groupNumber):
        self.groupNumber = groupNumber


students = [
    Student("Саша", 21, "11B"),
    Student("Иван", 19, "11A"),
    Student("Дима", 21, "10C"),
    Student("Настя", 19, "10B"),
    Student("Олег", 22, "14D")
]
