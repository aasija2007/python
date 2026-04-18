import csv
filename = 'patients.csv'
with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['ID', 'Name', 'Age', 'Gender', 'Disease'])

print("Hospital Patient Management System Started\n")
while True:
    print("Menu:")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Exit")
    
    choice = input("Enter your choice (1-3): ")
    
    if choice == '1':
        patient_id = input("Enter Patient ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        gender = input("Enter Gender: ")
        disease = input("Enter Disease: ")
        
        with open(filename, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([patient_id, name, age, gender, disease])
        
        print("Patient added successfully!\n")
    
    elif choice == '2':
        with open(filename, mode='r') as file:
            reader = csv.reader(file)
            print("\n--- Patient Records ---")
            for row in reader:
                print(', '.join(row))
            print("------------------------\n")
    
    elif choice == '3':
        print("Exiting program. Goodbye!")
        break
    
    else:
        print("Invalid choice! Please enter 1, 2, or 3.\n") 