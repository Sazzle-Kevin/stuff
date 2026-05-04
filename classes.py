#### Classes
### Head

ex_num = 0


def abstand(n):
    print("\n" * (n - 1))


def n_ex(t):
    global ex_num
    ex_num += 1
    text = f"  Aufgabe {ex_num} - {t}  "
    abstand(5)
    print(text.center(66, "="))
    abstand(2)


#
## Aufgabe 1:
n_ex("Create a Book Class")


# "Define class Book
# Book should have __init__() method that takes parameters from books's name:
#   name, author, release_date
# Store these parameters as attributes of the instance
# Optionally:
#   Include a boolean attribute read initialized to False to track if the books has been read"


class Book:

    def __init__(self, name, author, release_date):
        self.name = name
        self.author = author
        self.release_date = release_date
        self.read = False

    def __str__(self):
        return f"Book: {self.name}, Author: {self.author}, Release date: {self.release_date}, Finished reading: {self.read}"


first_book = Book("Bob's cat", "Bob", 2000)
print(first_book)


#
## Aufgabe 2:
n_ex("Create a BookCollextion Class")

# "
# Define a class named BookCollextion
# In the __init__() method, initialize the books to a list of books passed to the constructor or an empty list
# If you pass a list, verify its elements are indeed instances of a Book
# Otherwise:
#   Raise and exception"
book1 = Book("Bob leaves the house", "Bob", 2001)
book2 = Book("Bob touches grass", "Bob", 2002)
book3 = Book("Bob was allergic to grass and died", "Bob's brother", 2003)


class BookCollection:

    def __init__(self, books=None):
        self.books = []
        if isinstance(books, list) and all(isinstance(b, Book) for b in books):
            self.books = books
        else:
            raise TypeError("This is no Book object.")

    def __str__(self):
        return f"\nMy read books:\n{'\n\n'.join(str(b) for b in self.books)}"

    def add_book(self, books):
        if isinstance(books, Book):
            self.books.append(books)
            print(f"\nNew Book added to collection:\n {books.name}")
        else:
            raise TypeError("This is no Book object.")

    def mark_as_read(self, book_name):
        for b in self.books:
            if b.name == book_name:
                b.read = True
                break
        else:
            print(f"\n Book {book_name} not found in collection.")


book_coll = BookCollection([book1, book2])
print(book_coll)


#
## Aufgabe 3:
n_ex("Add Books to the Collection")

# "Within the BookCollection class, create a method add_book(self, books)
#  that takes a Book object as a parameter and adds it to the collextion
#  (self.books)
# Verify every new entry is indeed an instance of Book
# Otherwise:
#   Raise and exception"

book_coll.add_book(book3)
print(book_coll)


#
## Aufgabe 4:
n_ex("Mark Books as Read")

# "In the BookCollection class, implement a method mark_as_read(self,book_name) that:
#   Searches for a book by its name in the collection
#   If found:
#       Sets its read attribute to True
#   If not found:
#       Optionally prints a message indicating the book isn't in the collection"

book_coll.mark_as_read("Bob leaves the house")
print(book_coll)


abstand(2)
