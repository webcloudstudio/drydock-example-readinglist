"""Book submission validation.

Rejects a book submission whose title or author is empty after trimming surrounding
whitespace. Uses the standard library only.
"""


class BookValidationError(ValueError):
    """Raised when a book submission has an empty title or author.

    ``field`` is the name of the empty field, ``"title"`` or ``"author"``. The message
    also names that field.
    """

    def __init__(self, field: str) -> None:
        self.field = field
        super().__init__(f"{field} must not be empty")


def validate_book(title: str, author: str) -> tuple[str, str]:
    """Return the accepted ``(title, author)`` with surrounding whitespace removed.

    Raises:
        BookValidationError: if ``title`` or ``author`` is empty or whitespace-only.
            ``title`` is checked first, so it is named when both are empty.
    """
    stripped_title = title.strip()
    if not stripped_title:
        raise BookValidationError("title")

    stripped_author = author.strip()
    if not stripped_author:
        raise BookValidationError("author")

    return stripped_title, stripped_author
