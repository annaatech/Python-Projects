# UbuntuTech Community Solutions participant attendance and resource usage
participants = []

# Add participant information
def add_participant():
    try:
        total_entries = int(input("Enter number of participants to capture: "))
        for i in range(total_entries):
            print("\n Participant", i + 1)
        
            name = input("Enter participant's name: ")
            if name == "":
                print("Error: Name cannot be empty.")
                continue
            programme = input("Enter programme name: ")
            attendance = input("Enter attendance (Present/Absent): ")
            date = input("Enter date (YYYY-MM-DD): ")
            if attendance == "Absent":
                resource = "N/A"
            else:
                resource = input("Enter resource used: ")
                                   
# Store participant information in a dictionary
            participant = {
                "name": name,
                "programme": programme,
                "attendance": attendance,
                "date": date,
                "resource": resource,
            }
            participants.append(participant)
    except:
        print("Invalid input! Please try again.")
        
        
# Display participants and their records
def display_participants():
    print("\n=== Participant Records ===")
    for p in participants:
        print(p)
        

def attendance_summary():
    present_count = 0
    absent_count = 0
    for p in participants:
        if p["attendance"].lower() == "present":
            present_count += 1
        else:
            absent_count += 1
    print("\nTotal Present:", present_count)
    print("Total Absent:", absent_count)
    if present_count >=5:
        print("Great attendance! Keep it up!")
    else:
        present_count <=2
        print("Warning: Low attendance!")

def resource_summary():
    resources = {}
    for p in participants:
        r = p["resource"]
        # Skip absent entiries
        if r == "N/A":
            continue
        if r in resources:
            resources[r] += 1
        else:
            resources[r] = 1
    print("\n=== Resource Usage Summary ===")
    if len(resources) == 0:
        print("No resources used.")
    else:
        for r, count in resources.items():
            print(r, "used", count, "times")
        
# Output summary of participants, attendance, and resource usage
def main():
    while True:
        print("\n1. Add Participant")
        print("2. View Participants")
        print("3. View AttendanceSummary")
        print("4. View Resource Summary")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_participant()
        elif choice == "2":
            display_participants()
        elif choice == "3":
            attendance_summary()
        elif choice == "4":
            resource_summary()
        elif choice == "5":
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
        
