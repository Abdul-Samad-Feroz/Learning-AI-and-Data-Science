f_name = input("Enter first your name: ")
l_name = input("Enter last your name: ")
age = int(input("Enter your age: "))
Grade = int(input("Enter you class: "))
fullName = f"{f_name} {l_name}"

print(f"Student name: {fullName.upper()}")
print(f"{fullName} is {age} years old and studies in class {Grade}")
print(f"The students age after 5 yaers: {age+5}")


products = ["Laptop", "Mouse", "Keyboard", "USB"]
products.append("Headphones")
products.remove("Mouse")

print(len(products))
print(products[0:-1:2])
print(sorted(products))


marks = (78, 85, 92, 67, 88)
total_marks = sum(marks)
average_marks = total_marks / len(marks)
highest_marks = max(marks)
lowest_marks = min(marks)
number_of_subjects = len(marks)

print(f"Total marks: {total_marks}")
print(f"Average marks: {average_marks}")
print(f"Highest marks: {highest_marks}")
print(f"Lowest marks: {lowest_marks}")
print(f"Number of subjects: {number_of_subjects}")


cities = {"Karachi", "Lahore", "Karachi", "Islamabad", "Lahore", "Quetta", "Karachi"}
print(f"Unique cities: {cities}")

cities.add("Peshawar")
cities.remove("Quetta")
print(f"Number of unique cities after modifications: {len(cities)}")


e_name = "IT EXHIBITION"
organizer = "Microsoft"
reg_fess = 500

students = ["Anas", "Ahmed", "Ali," "Zeeshan", "Tariq"]
event_date = (5, 12, 2026)

group_a = ["Ali", "Ahmed", "Sara", "Hina"]
group_b = ["Sara", "Hina", "Usman", "Bilal"]

g_a = set(group_a)
g_b = set(group_b)

print(g_a.intersection(g_b))
print(g_a.union(g_b))
print(g_a.difference(g_b))

print(f"\n\n{organizer} is helding a big {e_name} on {event_date}.")
print(f"Registration fees: {reg_fess}")
