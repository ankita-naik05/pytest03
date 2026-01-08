from library import library_book_details

def test_library_book_details():
    result = library_book_details(
        101,
        "python programming",
        "guido van rossum",
        2020
    )

    expected = (
        "bookID : 101\n"
        "Title : python programming\n"
        "author : guido van rossum\n"
        "year : 2020\n"
    )

    assert result == expected
