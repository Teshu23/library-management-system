import csv
import os

def add_books():
    file_exists = os.path.isfile("library.csv")
    with open("library.csv", "a", newline="") as f:
        w = csv.writer(f)
        if not file_exists:
            w.writerow(["BookID", "BookName", "AuthorName", "Category"])
        while True:
            bid = input("Enter Book ID: ")
            bn = input("Enter book name: ")
            an = input("Enter author name: ")
            cat = input("Enter category of the book: ")
            w.writerow([bid, bn, an, cat])
            ch_more = input("More records (y/n)? ")
            if ch_more.lower() == "n":
                break

def view_books():
    if not os.path.isfile("library.csv"):
        print("No books found. Please add books first.")
        return
    with open("library.csv", "r", newline="") as f:
        rows = list(csv.reader(f))
        if len(rows) <= 1:
            print("No records found.")
            return
        w1 = max(len(row[0]) for row in rows) + 2
        w2 = max(len(row[1]) for row in rows) + 2
        w3 = max(len(row[2]) for row in rows) + 2
        w4 = max(len(row[3]) for row in rows) + 2
        border = "-" * (w1 + w2 + w3 + w4 + 13)

        print(border)
        for row in rows:
            print(f"|{row[0]:<{w1}}|{row[1]:<{w2}}|{row[2]:<{w3}}|{row[3]:<{w4}}|")
            print(border)

def search_book():
    if not os.path.isfile("library.csv"):
        print("Library database is empty.")
        return
    target_id = input("Enter the Book ID: ")
    with open("library.csv", "r", newline="") as f:
        rows = list(csv.reader(f))
        header = rows[0]
        for row in rows[1:]:
            if row[0] == target_id:
                print("The book has been found:")
                table = [header, row]
                w1 = max(len(r[0]) for r in table) + 2
                w2 = max(len(r[1]) for r in table) + 2
                w3 = max(len(r[2]) for r in table) + 2
                w4 = max(len(r[3]) for r in table) + 2
                border = "-" * (w1 + w2 + w3 + w4 + 13)

                print(border)
                for r in table:
                    print(f"|{r[0]:<{w1}}|{r[1]:<{w2}}|{r[2]:<{w3}}|{r[3]:<{w4}}|")
                    print(border)
                return
    print("Book not found. Book ID is invalid.")

def issue_book():
    if not os.path.isfile("library.csv"):
        print("Library database is empty.")
        return
    bid = input("Enter Book ID of the book you want to issue: ")
    issue_date = input("Enter issuing date (YYYY-MM-DD): ")
    due_date = input("Enter due date (YYYY-MM-DD): ")

    found_book = None
    with open("library.csv", "r", newline="") as f:
        rows = list(csv.reader(f))
        for row in rows[1:]:
            if row[0] == bid:
                found_book = row
                break

    if not found_book:
        print("The Book ID is invalid.")
        return

    file_exists = os.path.isfile("issue.csv")
    with open("issue.csv", "a", newline="") as g:
        k = csv.writer(g)
        if not file_exists:
            k.writerow(["Book ID", "Book Name", "Author Name", "Category", "Issue Date", "Due Date", "Status"])
        k.writerow([found_book[0], found_book[1], found_book[2], found_book[3], issue_date, due_date, "Issued"])

    print(f"Book ID {bid} is issued to you successfully.")
    print("Issuing date:", issue_date)
    print("Due date:", due_date)

def view_issued():
    if not os.path.isfile("issue.csv"):
        print("No issued books found.")
        return
    with open("issue.csv", "r", newline="") as g:
        rows = list(csv.reader(g))
        issued_rows = [rows[0]] + [r for r in rows[1:] if r[6] == "Issued"]
        if len(issued_rows) <= 1:
            print("No records found.")
            return
        w1 = max(len(r[0]) for r in issued_rows) + 2
        w2 = max(len(r[1]) for r in issued_rows) + 2
        w3 = max(len(r[2]) for r in issued_rows) + 2
        w4 = max(len(r[3]) for r in issued_rows) + 2
        w5 = max(len(r[4]) for r in issued_rows) + 2
        w6 = max(len(r[5]) for r in issued_rows) + 2
        w7 = max(len(r[6]) for r in issued_rows) + 2
        border = "-" * (w1 + w2 + w3 + w4 + w5 + w6 + w7 + 22)

        print(border)
        for r in issued_rows:
            print(f"|{r[0]:<{w1}}|{r[1]:<{w2}}|{r[2]:<{w3}}|{r[3]:<{w4}}|{r[4]:<{w5}}|{r[5]:<{w6}}|{r[6]:<{w7}}|")
            print(border)

def return_book():
    if not os.path.isfile("issue.csv"):
        print("No issued books found.")
        return
    ret_id = input("Enter Book ID of the book you want to return: ")
    ret_date = input("Enter date of returning the book (YYYY-MM-DD): ")

    with open("issue.csv", "r", newline="") as g:
        rows = list(csv.reader(g))

    updated = False
    for row in rows[1:]:
        if row[0] == ret_id and row[6] == "Issued":
            row[6] = f"Returned ({ret_date})"
            updated = True
            break

    if updated:
        with open("issue.csv", "w", newline="") as g:
            w = csv.writer(g)
            w.writerows(rows)
        print(f"Book ID {ret_id} is returned successfully.")
        print("Return Date:", ret_date)
    else:
        print("The book has already been returned or the Book ID is invalid.")

def view_returned():
    if not os.path.isfile("issue.csv"):
        print("No records found.")
        return
    with open("issue.csv", "r", newline="") as g:
        rows = list(csv.reader(g))
        returned_rows = [rows[0]] + [r for r in rows[1:] if r[6].startswith("Returned")]
        if len(returned_rows) <= 1:
            print("No records found.")
            return
        w1 = max(len(r[0]) for r in returned_rows) + 2
        w2 = max(len(r[1]) for r in returned_rows) + 2
        w3 = max(len(r[2]) for r in returned_rows) + 2
        w4 = max(len(r[3]) for r in returned_rows) + 2
        w5 = max(len(r[4]) for r in returned_rows) + 2
        w6 = max(len(r[5]) for r in returned_rows) + 2
        w7 = max(len(r[6]) for r in returned_rows) + 2
        border = "-" * (w1 + w2 + w3 + w4 + w5 + w6 + w7 + 22)

        print(border)
        for r in returned_rows:
            print(f"|{r[0]:<{w1}}|{r[1]:<{w2}}|{r[2]:<{w3}}|{r[3]:<{w4}}|{r[4]:<{w5}}|{r[5]:<{w6}}|{r[6]:<{w7}}|")
            print(border)

print("=======================")
print("******** LIBRARY MANAGEMENT SYSTEM ********")
print("=======================")

while True:
    print("==========")
    print("Main Menu")
    print("==========")
    print("1. Add books")
    print("2. View all books")
    print("3. Search book & details")
    print("4. Issue Books")
    print("5. View Issued books")
    print("6. Return Books")
    print("7. View Returned books")
    print("8. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        add_books()
    elif ch == 2:
        view_books()
    elif ch == 3:
        search_book()
    elif ch == 4:
        issue_book()
    elif ch == 5:
        view_issued()
    elif ch == 6:
        return_book()
    elif ch == 7:
        view_returned()
    elif ch == 8:
        print("Exiting Library Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 8.")



