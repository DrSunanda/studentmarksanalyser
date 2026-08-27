name = input("Enter student full name: ")

subjects = ["Python", "Database", "Maths", "English", "Computer" ]

marks = []

for subject in subjects:

    mark = float (input(f"Enter marks for {subjects}: "))

    marks.append(mark)

total = sum(marks)

average = total / len(marks)

if average >= 90:

    grade = "A+"

elif average >= 80:

    grade = "A"

elif average >= 70:

    grade = "B"

elif average >= 60:

    grade = "B+"

elif average >= 50:

    grade = "D"

else:

    grade = "F"

result = "PASS" if average >= 40 else "FAIL"

print(f"Student Name :  {name}")

print(f"Total Marks  :  {total}")

print(f"Average      :  {average:.2f}")

print(f"Grade        :  {grade}")

print(f"Result       :  {result}")