# Dictionary for 3 Students with marks

students = {
    "Alice": 75,
    "Bob": 85,
    "Charlies": 90,
} 

# Add a new student
students["David"] = 80

# Update a mark
students["Bob"] = 95

# Calcualte average mark
average_mark = sum(students.values()) / len(students)

#Display all data using a loop
print("Student Marks:")
for student, mark in students.items():
    print(f"{student}: {mark}")
    
#Display average mark
print("Average Mark:", average_mark)

# Original Dictionary
subjects = {
    "Mathematics": 90,
    "Science": 65,
    "History": 80,
}

# Add two new subjects
subjects["English"] = 50
subjects["Geography"] = 75

# Update atleast one mark
subjects["Science"] = 70

# Display all subjects and marks 
print("Subjects and Marks:")
for subject, mark in subjects.items():
    print(subject, ":", mark)
    
#Display Highest Mark and Lowest Mark
highest_mark = max(subjects.values())
lowest_mark = min(subjects.values())
    
print("Highest Mark:", highest_mark)
print("Lowest Mark:", lowest_mark)
