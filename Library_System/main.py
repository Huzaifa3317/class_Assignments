import books,members
def issue_book():
    mem_id=input("Enter Member Id")
    bok_id=input("Enter Book Id")
    if members.check_member(mem_id):
        if books.check_book(bok_id):
            with open("records.txt","a+") as file:
                file.write(f"Member Id: {mem_id}\n")
                file.write(f"Book Id: {bok_id}\n")
                file.write(f"----------------\n")
            print("Book Issued Successfully")
            books.update_book_quantity(bok_id, -1)

def check_issued_book(mem_id, bok_id):
    with open("records.txt", "r") as file:
        data = file.readlines()

    for i, line in enumerate(data):
        if line.startswith("Member Id:"):
            stored_mem_id = line.split(":")[1].strip()

            if stored_mem_id == mem_id:
                if data[i+1].startswith("Book Id:"):
                    stored_bok_id = data[i+1].split(":")[1].strip()

                    if stored_bok_id == bok_id:
                        return True

    return False

def return_book():
    mem_id = input("Enter Member Id: ")
    bok_id = input("Enter Book Id: ")

    if members.check_member(mem_id):
        if check_issued_book(mem_id, bok_id):

            books.update_book_quantity(bok_id, 1)

            with open("records.txt", "r") as file:
                data = file.readlines()

            for i, line in enumerate(data):
                if line.startswith("Member Id:"):
                    stored_mem_id = line.split(":")[1].strip()

                    if stored_mem_id == mem_id:
                        stored_bok_id = data[i+1].split(":")[1].strip()

                        if stored_bok_id == bok_id:
                            del data[i:i+3]
                            break

            with open("records.txt", "w") as file:
                file.writelines(data)

            print("Book Returned Successfully")
            books.update_book_quantity(bok_id, 1)

        else:
            print("This Book Was Not Issued To This Member")

def view_issued_books():
    with open("records.txt", "r") as file:
        data = file.read()

        if data:
            print("\n===== ISSUED BOOKS =====")
            print(data)
        else:
            print("No Books Currently Issued")
while True:
    print("===== Library Management =======")
    print("Menu")
    print("""
1. Add Book
2. View Books
3. Register Member
4. Issue Book
5. Return Book
6. View Issued Books
7. Exit
    """)
    opt=int(input("Enter An Option"))
    if opt==1:
        books.add_book()
    elif opt==2:
        books.view_books()
    elif opt==3:
        members.register_member()
    elif opt==4:
        issue_book()
    elif opt==5:
        return_book()
    elif opt==6:
        view_issued_books()
    elif opt==7:
        print("Exited")
        break
    else:
        print("Invalid Choice Selected")
