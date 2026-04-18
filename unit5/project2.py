def create_note():
    filename = input("Enter the name of your note file (e.g., notes.txt): ")
    note = input("Write your note:\n")
    with open(filename, "a") as file:
        file.write(note + "\n")
    
    print("Note saved successfully!\n")

def read_notes():
    filename = input("Enter the name of your note file to read: ")
    try:
        with open(filename, "r") as file:
            print("\nYour Notes:")
            print(file.read())
    except FileNotFoundError:
        print("No such file found. Please create a note first.\n")

def main():
    while True:
        print("=== File-Based Notes App ===")
        print("1. Create a note")
        print("2. Read notes")
        print("3. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            create_note()
        elif choice == "2":
            read_notes()
        elif choice == "3":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")
if __name__ == "__main__":
    main()