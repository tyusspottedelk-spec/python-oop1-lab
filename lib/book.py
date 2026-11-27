#!/usr/bin/env python3

class Book:
    """Represent a book with a title and a validated page count."""

    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the number of pages."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """Set an integer page count; reject booleans and other values."""
        # bool is an int subclass, but it is not a valid page count.
        if isinstance(value, int) and not isinstance(value, bool):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Print the page-turning message."""
        print("Flipping the page...wow, you read fast!")