students = {
    "Rahul": 85,
    "Rohit": 92,
    "Golu": 78,
    "Mohit": 88
}
name = input("Enter student name: ")

if name in students:
    print(f"Marks of {name} = {students[name]}")
else:
    print("Student not found in records.")