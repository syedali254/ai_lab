import json

class Book:

    def __init__(self,isbn,title,author,quantity):
        self.isbn=isbn
        self.title=title 
        self.author=author 
        self.quantity=quantity
        self.available_quantity = quantity



class Member:
    def __init__(self, mid, name):
        self.id = mid
        self.name = name
        self.borrowed_books = [] # List of ISBNs
        self.max_books = 3

class Library:
    def __init__(self,name):
        self.name=name
        self.members={}
        self.books={}

    def add_books(self,isbn,title,author,quantity):
        self.books[isbn]=Book(isbn,title,author,quantity)
        print(f"Book  '{title}' added succesfully")

    def register_member(self,mid,name):
        self.members[mid]=Member(mid,name)
        print(f"Member '{name}' added succesfullt ")


    def borrow_book(self,mid,isbn):
        if mid not in self.members:
            print(f"member not found")
            return
        if isbn not in self.books:
            print(f"book not found")
            return
        

        member=self.members[mid]
        book=self.books[isbn]

        if len(member.borrowed_books) >= (member.max_books):
            print(f"sorry cant register book maximum limit reached")
            return

        elif book.available_quantity <=0:
            print(f"Book not avaaible") 
            return
        
        else:
            book.available_quantity-=1
            member.borrowed_books.append(isbn)
            print(f"Book '{book.title}' isseud successfuly to '{member.name}'")



    def return_book(self,mid,isbn):
        member=self.members[mid]
        book=self.books[isbn]

        if mid in self.members and isbn in member.borrowed_books:
            member.borrowed_books.remove(isbn)
            book.available_quantity+=1

            print(f"'{book.title}' returned succesfully by '{member.name}'")

        else:
            print(f"invalid member id or isbn number")


    def save_data(self):
        data = {
            "books": {k: v.__dict__ for k, v in self.books.items()},
            "members": {k: v.__dict__ for k, v in self.members.items()}
        }
        with open("library_data.json", "w") as f:
            json.dump(data, f)
        print("Data saved to library_data.json")



lib = Library("FAST Peshawar Library")
while True:
    print(f"\n--- {lib.name} Management ---")
    print("1. Add Book\n2. Register Member\n3. Borrow Book\n4. Return Book\n5. Save & Exit")
    ch = input("Choice: ")
    if ch == '1':
        lib.add_books(input("ISBN: "), input("Title: "), input("Author: "), int(input("Qty: ")))
    elif ch == '2':
        lib.register_member(input("Member ID: "), input("Name: "))
    elif ch == '3':
        lib.borrow_book(input("Member ID: "), input("ISBN: "))
    elif ch == '4':
        lib.return_book(input("Member ID: "), input("ISBN: "))
    elif ch == '5':
        lib.save_data()
        break