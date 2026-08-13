book_count = int(input("Enter your book count: "))
books = []

for i in range(book_count):
    book = []

    book_id = int(input("Enter book ID: "))
    name_book = input("Enter book name: ")
    total_copies = int(input("Enter total copies: "))
    available_copies = int(input("Enter available copies: "))

    book.append(name_book)
    book.append(total_copies)
    book.append(available_copies)
    book.append(book_id)

    books.append(book)


person_count = int(input("Enter person count: "))
persons = []

for i in range(person_count):
    person = []

    person_name = input("Enter person name: ")
    person_family = input("Enter person family: ")
    person_id = int(input("Enter person ID: "))

    person.append(person_name)
    person.append(person_family)
    person.append(person_id)

    persons.append(person)


loan_count = int(input("Enter loan count: "))
trusts = []

for i in range(loan_count):
    book_id = int(input("Enter book ID: "))
    person_id = int(input("Enter person ID: "))
    return_time = input("Enter return time: ")

    for book in books:
        if book[3] == book_id:
            if book[2] >= 1:
                book[2] -= 1

                trust = []
                trust.append(book_id)
                trust.append(person_id)
                trust.append(return_time)

                trusts.append(trust)

                print("Book borrowed successfully.")
            else:
                print("This book is not available.")
            break
    else:
        print("Book not found.")


# Return book
return_book_id = int(input("Enter book ID to return: "))
return_person_id = int(input("Enter person ID: "))

for trust in trusts:
    if trust[0] == return_book_id and trust[1] == return_person_id:

        for book in books:
            if book[3] == return_book_id:
                book[2] += 1
                break

        trusts.remove(trust)

        print("Book returned successfully.")
        break

else:
    print("Loan record not found.")


# Search book
search_book_id = int(input("Enter book ID to search: "))

for book in books:
    if book[3] == search_book_id:
        print("Book found:", book)
        break
else:
    print("Book not found.")


# Search person
search_person_id = int(input("Enter person ID to search: "))

for person in persons:
    if person[2] == search_person_id:
        print("Person found:", person)
        break
else:
    print("Person not found.")
