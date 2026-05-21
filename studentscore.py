# Student Score Calculator
print("=== Student Score Calcultor ===")
name = input("Enter student name: ")
scores = []
for i in range (3):
    while True:
        try:
            score = float(input(f"Enter score {i+1}: "))
            if 0 <= score <=100:
                scores.append(score)
                break
            else:
                print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")
average = sum(scores) / len(scores)
print("\n=== Results ===")
print("Student Name:", name)
print("Average Score:",round(average, 2))
if average >=50:
    print("Status: Pass")
else:
    print("Status: Fail")
            