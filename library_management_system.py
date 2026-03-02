import os

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title.title()  # String function
        self.author = author.title()
        self.status = "Available"

    def __str__(self):
        return f"{self.book_id},{self.title},{self.author},{self.status}"


class Library:
    def __init__(self, filename="library.txt"):
        self.filename = filename
        if not os.path.exists(self.filename):
            open(self.filename, "w").close()

    # Add Book
    def add_book(self):
        try:
            book_id = input("Enter Book ID: ").strip()
            title = input("Enter Book Title: ").strip()
            author = input("Enter Author Name: ").strip()

            if not book_id or not title or not author:
                raise ValueError("All fields are required!")

            book = Book(book_id, title, author)

            with open(self.filename, "a") as file:
                file.write(str(book) + "\n")

            print("✅ Book Added Successfully!")

        except Exception as e:
            print("❌ Error:", e)

    # View Books
    def view_books(self):
        try:
            with open(self.filename, "r") as file:
                books = file.readlines()

                if not books:
                    print("📂 No books found!")
                    return

                print("\n📚 Library Books:")
                print("-" * 50)
                for book in books:
                    data = book.strip().split(",")
                    print(f"ID: {data[0]} | Title: {data[1]} | Author: {data[2]} | Status: {data[3]}")

        except FileNotFoundError:
            print("File not found!")

    # Search Book
    def search_book(self):
        try:
            keyword = input("Enter title to search: ").strip().lower()

            found = False
            with open(self.filename, "r") as file:
                for line in file:
                    if keyword in line.lower():  # String function
                        data = line.strip().split(",")
                        print(f"Found -> ID: {data[0]}, Title: {data[1]}, Author: {data[2]}, Status: {data[3]}")
                        found = True

            if not found:
                print("❌ Book not found!")

        except Exception as e:
            print("Error:", e)

    # Issue Book
    def issue_book(self):
        try:
            book_id = input("Enter Book ID to issue: ").strip()
            updated_books = []
            found = False

            with open(self.filename, "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if data[0] == book_id and data[3] == "Available":
                        data[3] = "Issued"
                        found = True
                        print("📕 Book Issued Successfully!")
                    updated_books.append(",".join(data))

            if not found:
                print("❌ Book not available or not found!")

            with open(self.filename, "w") as file:
                for book in updated_books:
                    file.write(book + "\n")

        except Exception as e:
            print("Error:", e)

    # Return Book
    def return_book(self):
        try:
            book_id = input("Enter Book ID to return: ").strip()
            updated_books = []
            found = False

            with open(self.filename, "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if data[0] == book_id and data[3] == "Issued":
                        data[3] = "Available"
                        found = True
                        print("📗 Book Returned Successfully!")
                    updated_books.append(",".join(data))

            if not found:
                print("❌ Book not found or already available!")

            with open(self.filename, "w") as file:
                for book in updated_books:
                    file.write(book + "\n")

        except Exception as e:
            print("Error:", e)

    # Delete Book
    def delete_book(self):
        try:
            book_id = input("Enter Book ID to delete: ").strip()
            updated_books = []
            found = False

            with open(self.filename, "r") as file:
                for line in file:
                    data = line.strip().split(",")
                    if data[0] != book_id:
                        updated_books.append(line.strip())
                    else:
                        found = True

            if found:
                print("🗑 Book Deleted Successfully!")
            else:
                print("❌ Book not found!")

            with open(self.filename, "w") as file:
                for book in updated_books:
                    file.write(book + "\n")

        except Exception as e:
            print("Error:", e)


# Main Menu
def main():
    library = Library()

    while True:
        print("\n===== 📚 LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Delete Book")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                library.add_book()
            elif choice == 2:
                library.view_books()
            elif choice == 3:
                library.search_book()
            elif choice == 4:
                library.issue_book()
            elif choice == 5:
                library.return_book()
            elif choice == 6:
                library.delete_book()
            elif choice == 7:
                print("Thank you! 👋")
                break
            else:
                print("Invalid choice!")

        except ValueError:
            print("❌ Please enter a valid number!")

if __name__ == "__main__":
    main()