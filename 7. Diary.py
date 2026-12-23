while True:
    print("----My diary app----")
    print("1. Write new note")
    print("2. Read old notes")
    print("3. Exit")

    choice = input("Select your option (1-3)")

    if choice == "1":
        note = input("Write note :")
        file = open("Note.txt","a")
        file.write(note + "\n")
        file.close()

    elif choice == "2":
        file =  open("Note.txt","r")
        read = file.read()
        print(read)
        file.close()

    elif choice == "3":
        print("Allah Hafiz")
        break

    else:
        print("Wrong Option!")