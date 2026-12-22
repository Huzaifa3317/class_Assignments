def add_book():
    book_id=input("Enter Book Id: ")
    book_name=input("Enter Book Name: ")
    author=input("Enter Author Name: ")
    qty=int(input("Enter Quantity of Book"))
    with open("books.txt","a+") as file:
        file.write(f"Book Id: {book_id}\n")
        file.write(f"Book Name: {book_name}\n")
        file.write(f"Author Name: {author}\n")
        file.write(f"Quantity: {qty}\n")
        file.write(f"----------------------\n")
    print("Book Added Sucessfully")
def view_books():
    with open("books.txt","r") as file:
        books_data=file.read()
        print(books_data)
def check_book(book_id):
    with open("books.txt", "r") as file:
        data = file.readlines()

    for i, line in enumerate(data):
        if line.startswith("Book Id:"):
            stored_id = line.split(":")[1].strip()

            if stored_id == book_id:
                print("Book Found")

                for j in range(i + 1, len(data)):
                    if data[j].startswith("Quantity:"):
                        quantity = int(data[j].split(":")[1].strip())

                        if quantity > 0:
                            print("Quantity Available")
                            return True
                        else:
                            print("Book Out of Stock")
                            return False

    print("Book not Found")
    return False

def update_book_quantity(book_id, change):
    with open("books.txt", "r") as file:
        data = file.readlines()

    for i, line in enumerate(data):
        if line.startswith("Book Id:"):
            stored_id = line.split(":")[1].strip()

            if stored_id == book_id:
                for j in range(i + 1, len(data)):
                    if data[j].startswith("Quantity:"):
                        quantity = int(data[j].split(":")[1].strip())

                        quantity = quantity + change

                        data[j] = f"Quantity: {quantity}\n"
                        break

                break

    with open("books.txt", "w") as file:
        file.writelines(data)
