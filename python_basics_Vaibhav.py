Name = input("What is your name:")
Age = int(input("what is your age:"))
Height = float(input("what is your height in meters:"))
is_student = bool(input("Are you a student:"))
print(Name, Age, Height, is_student)
print(f"Name: {Name} | Age: {Age} | Height: {Height} | Are you a student?: {is_student}")
M = Age*12
D = Age*365
R = Age%7
P = Age**2
print(f"Age in months: {M} | Age in Days: {D} | Reaminder when divided with 7: {R} | Age when multplied with power 2: {P}")