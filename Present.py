python_club = ["Asha", "Ravi", "Meena", "Karan"]
ai_club = ["Meena", "Divya", "Ravi"]
both = []
for student in python_club:
    if student in ai_club:
        both.append(student)
print("Python club :", python_club)
print("AI club     :", ai_club)
print("In both     :", both)