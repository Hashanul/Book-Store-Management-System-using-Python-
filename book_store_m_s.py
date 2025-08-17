import json
book_list = {}
book_index = 0

class Book:

    def __init__(self, title, author, book_id, genre, price, quantity_in_stock):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.genre = genre
        self.price = price
        self.quantity_in_stock = quantity_in_stock


class Book_Service:

    def add_book(self):
        global book_index
        book_index = book_index + 1

        book_id = book_index
        title = input("Title: ")
        author = input("Author: ")
        genre = input("Genre: ")
        price = input("Price: ")
        if price.isdigit():
            price = float(price)
        else:
            print("Price take Only Number! ")

        quantity_in_stock = input("Stock Quantity: ")
        if quantity_in_stock.isdigit():
            quantity_in_stock = int(quantity_in_stock)
        else:
            print("Quantity takes only Digit!")

        newBook = Book(
            title= title,
            author= author,
            book_id= book_id,
            genre= genre,
            price= price,
            quantity_in_stock= quantity_in_stock
            )
        
        for id in book_list:
            if book_list[id].title == newBook.title:
                print("duplicate book title")
                return
        
        book_list[title] = newBook

        booksDict = [book_list[title].__dict__ for title in book_list]
        with open ("book.json", "w") as json_file:
            json.dump(booksDict, json_file)

        print ("Saved successfully!")
            

    def view_books(self):
        for title in book_list:
            book = book_list[title]
            print(f"Id: {book.book_id},  Title: {book.title}, Author: {book.author}, Genre: {book.genre}, Price: {book.price}, Quantity in Stock: {book.quantity_in_stock}")
    

    def search_book(self):
        searchBook = input("Which Book you Want: ")
        book = book_list.get(searchBook)

        if book != None :
            print("Book found")
            print(f"Id: {book.book_id},  Title: {book.title}, Author: {book.author}, Genre: {book.genre}, Price: {book.price}, Quantity in Stock: {book.quantity_in_stock}")
        else:
            print("This book was not Found!")
    

    def remove_book(self):
        remove_book_id = int(input("Remove Book id: "))

        for title in book_list:
            if book_list[title].book_id == remove_book_id:
                book_list.pop(title)
                print("Id was successfully Removed!")
                return
        else:
            print("Id was Not Found!")


bookService = Book_Service()

def main_menu():
    print("===============================")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Remove Book")
    print("0. Exit")
    print("===============================")
    
n = 1

def choice_fun():
    x = int(input("Enter A Number: "))
    return x

while n != 0:
    main_menu()
    n = choice_fun()

    if n == 1:
        bookService.add_book()

    elif n == 2:
        bookService.view_books()

    elif n == 3:
        bookService.search_book()

    elif n == 4:
        bookService.remove_book()
    elif n > 4:
        print("Invalid Choice Number!")    
    