student= {
    "Nishtha":"A",
    "Shreya":"B",
    "Meet":"C"
    }

print("1. Add a new student")
print("2. Update Student grade")
print("3. Display all student grade")
choice = int(input("Enter your choice:"))

if choice == 1:
   name =input("Enter student name:")
   grade=input("Enter student grade")
   student [name]=grade
   print("student added successfully")

elif choice == 2:
  name=input("Enter student name:")

  if name in student:
    grade=input("Enter new grade:")
    student[name]=grade
    print("Grade update successfully.")

  else:
      print("Student not found!")

elif choice == 3:
  print("Student grade:")
  for name, grade in student.items():
     print(name, ":",grade)

else:
    print("Invalid choice!!")


                 