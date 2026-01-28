class Student:
    def __init__(self, name, group, average_score):
        self.name = name
        self.group = group
        self.average_score = average_score

    def show_info(self):
        print(f"Студент: {self.name}, Група: {self.group}, Середній бал: {self.average_score}")

s1 = Student("Dima", "11A", 9.5)
s2 = Student("Anna", "11B", 10)

s1.show_info()
s2.show_info()
print("Програма для збереження інформації про студентів.")
