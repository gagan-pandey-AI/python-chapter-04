# count() method
# Kisi value ke kitni baar aane ko count karta hai

students = ("Gagan", "Rachit", "Ankur", "Gagan", "Udit", "Gagan")

result = students.count("Gagan")

print("Gagan appears:", result, "times") # additional



# index() method
# Kisi value ki first position (index) batata hai

students = ("Gagan", "Rachit", "Ankur", "Gagan", "Udit")

result = students.index("Ankur")

print("Index of Ankur:", result)



# len() function
# Tuple me total elements ki sankhya batata hai

students = ("Gagan", "Rachit", "Ankur", "Udit")

result = len(students)

print("Total elements:", result)


# in operator
# Check karta hai ki value tuple me hai ya nahi

students = ("Gagan", "Rachit", "Ankur")

print("Gagan" in students)


# * operator
# Tuple ko multiple times repeat karta hai

names = ("Gagan",)

result = names * 3

print(result)


# max() function
# Tuple ka sabse bada value return karta hai

numbers = (10, 50, 30, 80, 20)

print(max(numbers))



# min() function
# Tuple ka sabse chhota value return karta hai

numbers = (10, 50, 30, 80, 20)

print(min(numbers))



# sum() function
# Tuple ke saare numbers ka total nikalta hai

numbers = (10, 20, 30, 40)

print(sum(numbers))