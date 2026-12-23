"""Book validation tests: trimming, empty-title and empty-author rejection, boundaries."""

import pytest

from app_server.validation import BookValidationError, validate_book


def _rejected_field(title: str, author: str) -> str:
    """Call validate_book and return the rejected field name; fail if it is accepted."""
    with pytest.raises(BookValidationError) as excinfo:
        validate_book(title, author)
    return excinfo.value.field


# --- Acceptance: trimming -------------------------------------------------------------


def test_surrounding_spaces_are_removed_from_title_and_author():
    assert validate_book("  Dune  ", "  Frank Herbert  ") == ("Dune", "Frank Herbert")


def test_tabs_and_newlines_are_removed_as_surrounding_whitespace():
    assert validate_book("\tDune\n", "\nFrank Herbert\t") == ("Dune", "Frank Herbert")


def test_inner_whitespace_is_preserved():
    assert validate_book(" The  Left Hand ", " Ursula K. Le Guin ") == (
        "The  Left Hand",
        "Ursula K. Le Guin",
    )


def test_unpadded_values_are_returned_unchanged():
    assert validate_book("Dune", "Frank Herbert") == ("Dune", "Frank Herbert")


def test_return_value_is_a_two_tuple_of_strings():
    result = validate_book(" Dune ", " Frank Herbert ")
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert all(isinstance(part, str) for part in result)


# --- Acceptance: empty and whitespace-only rejection ----------------------------------


def test_empty_title_is_rejected_naming_title():
    assert _rejected_field("", "Frank Herbert") == "title"


def test_empty_author_is_rejected_naming_author():
    assert _rejected_field("Dune", "") == "author"


def test_whitespace_only_title_is_rejected_naming_title():
    assert _rejected_field("   ", "Frank Herbert") == "title"


def test_whitespace_only_author_is_rejected_naming_author():
    assert _rejected_field("Dune", " \t ") == "author"


def test_both_empty_names_title_first():
    assert _rejected_field("", "") == "title"


def test_empty_title_with_whitespace_author_names_title():
    assert _rejected_field("", "   ") == "title"


def test_rejection_error_message_names_the_field():
    with pytest.raises(BookValidationError) as excinfo:
        validate_book("", "Frank Herbert")
    assert str(excinfo.value) == "title must not be empty"


def test_author_rejection_error_message_names_the_field():
    with pytest.raises(BookValidationError) as excinfo:
        validate_book("Dune", "")
    assert str(excinfo.value) == "author must not be empty"


# --- Error type ----------------------------------------------------------------------


def test_book_validation_error_is_a_value_error():
    assert issubclass(BookValidationError, ValueError)


def test_empty_title_raises_book_validation_error_instance():
    with pytest.raises(BookValidationError):
        validate_book("", "Frank Herbert")


def test_empty_author_raises_book_validation_error_instance():
    with pytest.raises(BookValidationError):
        validate_book("Dune", "")


# --- Boundaries ----------------------------------------------------------------------


def test_single_character_title_and_author_are_accepted():
    assert validate_book("A", "B") == ("A", "B")


def test_single_character_padded_by_whitespace_is_accepted_and_trimmed():
    assert validate_book("  A  ", "  B  ") == ("A", "B")


def test_long_title_and_author_are_accepted_unchanged():
    long_title = "T" * 5000
    long_author = "A" * 5000
    assert validate_book(long_title, long_author) == (long_title, long_author)


def test_non_breaking_space_only_is_treated_as_whitespace_and_rejected():
    # str.strip() removes Unicode whitespace, including U+00A0.
    assert _rejected_field("\u00a0", "Frank Herbert") == "title"


# --- Idempotence ---------------------------------------------------------------------


def test_applying_validation_twice_gives_the_same_result():
    once = validate_book("  Dune  ", "  Frank Herbert  ")
    twice = validate_book(*once)
    assert twice == once == ("Dune", "Frank Herbert")
