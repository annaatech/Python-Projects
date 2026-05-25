# Classroom Colours (Create and Acess List)
colours = ["red", "blue", "green"]

print("Classroom Colours:")
print(colours[0]) # First Colour
print(colours[1]) # Second Colour


# Student Numbers (Modify List)
numbers = [1, 2, 3]

numbers.append(4) # add a new student number
numbers.remove(2) # remove a student number

print("\nUpdated Student Numbers:")
print(numbers)


# Student Names ( Loop through list)
names = ["Alice", "Bob", "John"]

print("\nGreeting Students:")
for name in names:
    print("Hello", name)
    
    
    # Student Marks(Built-in Functions)
    marks = [50, 75, 90]
    
    print("\nStudent Marks Analysis:")
    print("Total:", sum(marks)) # Total Marks
    print("Highest:", max(marks)) # Highest Mark
    print("Lowest:", min(marks)) # Lowest Mark
    