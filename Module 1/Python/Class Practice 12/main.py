# Initialization:
# __init__

class student:
    def __init__(self, name, city):
        self.name = name
        self.city = city
        print("Student name initialized:", self.name)
        print("Student city initialized:", self.city)


s1 = student("Kamran", "Lahore")
s2 = student("Farhan", "Karachi")


class student:
    def __init__(self, name, r_no, marks):
        self.name = name
        self.r_no = r_no
        self.marks = marks
    def show(self):
        print('Student name:', self.name)
        print('Student roll no:', self.r_no)
        print('Student marks:', self.marks)

s1 = student('Abdul Samad', 123456, 75)
s1.show()
s2 = student("Ali", 991087, 80)
s2.show()
