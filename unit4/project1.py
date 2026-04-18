library = []

def addbook():
    b = input("Enter book name: ")
    library.append(b)
    menu()

def show(i):
    if i == len(library):
        return
    print(library[i])
    show(i + 1)

def getbook(name, i):
    if i == len(library):
        print("Book not found")
        return

    if library[i].lower() == name.lower():
        print("Book issued")
        library.pop(i)
        return

    getbook(name, i + 1)

def menu():
    print("\n1 Add Book")
    print("2 Show Books")
    print("3 Get Book")
    print("4 Exit")

    c = int(input("Enter choice: "))

    if c == 1:
        addbook()
    elif c == 2:
        show(0)
        menu()
    elif c == 3:
        name = input("Enter book name: ")
        getbook(name, 0)
        menu()
    elif c == 4:
        print("Exiting...")
        return
    else:
        print("Invalid choice")
        menu()

menu()