# Bookstore OOP Lab

A small Python object-oriented programming exercise with two bookstore models:
`Book` and `Coffee`.

## Features

- `Book` stores a title and an integer page count. Invalid page-count values
  print a validation message and leave the previous value unchanged.
- `Book.turn_page()` prints a page-turning message.
- `Coffee` stores a price and a size (`Small`, `Medium`, or `Large`). Invalid
  sizes print a validation message and leave the previous value unchanged.
- `Coffee.tip()` prints a thank-you message and increases the price by 1.

## Class preview

The following image shows the classes implemented in `lib/`:

![Book and coffee class preview](docs/classes-preview.svg)

## Setup

This project uses Pipenv. From the repository root, install the dependencies
and activate the environment:

```console
pipenv install
pipenv shell
```

## Usage

```python
from lib.book import Book
from lib.coffee import Coffee

book = Book("And Then There Were None", 272)
book.turn_page()

coffee = Coffee(size="Large", price=3.50)
coffee.tip()
print(coffee.price)  # 4.5
```

Run the full test suite from the repository root:

```console
pytest
```

Run either class's tests independently:

```console
pytest -x lib/testing/book_test.py
pytest -x lib/testing/coffee_test.py
```
