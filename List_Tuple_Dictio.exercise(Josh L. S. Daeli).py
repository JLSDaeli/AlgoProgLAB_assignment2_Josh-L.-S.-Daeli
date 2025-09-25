Classroom = {"Students": [("Snap", 18, 84), ("Sam", 17, 90), ("Joe", 20, 91), ("Ben", 17, 87), ("Alf", 18, 88)]}

#1
Classroom["Students"].append(("James", 18, 89))
print(Classroom)

#2
Classroom["Students"].remove(("Snap", 18, 84))
print(Classroom)

#3
students = Classroom["Students"]
max_grade = max(student[2] for student in students)
top_students = [student[0] for student in students if student[2] == max_grade]
print(f"The highest grade in the classroom is {max_grade}, achieved by:")
for name in top_students:
    print(f" - {name}")

#4
sorted_Students = sorted(Classroom["Students"], key=lambda x: x[2], reverse=True)
print("Students:", sorted_Students)

#5
print(Classroom["Students"])