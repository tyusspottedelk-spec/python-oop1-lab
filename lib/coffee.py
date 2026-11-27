#!/usr/bin/env python3

class Coffee:
    """Represent a coffee with a validated size and a price."""

    def __init__(self, size, price):
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the coffee size."""
        return self._size

    @size.setter
    def size(self, value):
        """Set the size when it matches one of the supported options."""
        if value in ("Small", "Medium", "Large"):
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Print a thank-you message and add one to the price."""
        print("This coffee is great, here’s a tip!")
        self.price += 1