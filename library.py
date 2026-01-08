def main():
    # Sample data
    book_id = 101
    title = "python programming"
    author = "guido van rossum"
    year = 2020

    # Call the function
    details = library_book_details(book_id, title, author, year)
    print(details)


# Run the program
if __name__ == "__main__":
    main()
