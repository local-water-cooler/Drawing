# Chicken Drawing with Python

A simple computer graphics project that uses Python and the `campy` library to draw a chicken in an outdoor scene. The drawing is created by combining basic geometric shapes and displaying them in a graphical window.

## Features

- An 800 × 500 pixel graphical window titled `chicken`.
- A chicken with a body, head, wing, beak, eye, tail, legs, and feet.
- A background featuring a yellow sun, light green ground, and triangular decorations.
- Custom fill colors, object positioning, and shape layering.

## Requirements

- Python 3
- `campy` library
- A desktop environment capable of displaying graphical windows

## Installation

Install the required library using pip:

```bash
python3 -m pip install campy
```

## How to Run

Navigate to the directory containing `my_drawing.py` and run:

```bash
python3 my_drawing.py
```

A graphical window will open and display the chicken illustration.

## Graphics Objects

| Object | Purpose |
| --- | --- |
| `GWindow` | Creates the graphical window. |
| `GRect` | Draws the chicken's body, head, beak, tail, feet, and ground. |
| `GOval` | Draws the wing, eye, and sun. |
| `GLine` | Draws the legs and head feathers. |
| `GPolygon` | Draws triangular background decorations. |

## Learning Objectives

This project demonstrates fundamental Python graphics concepts:

- Creating and manipulating graphical objects.
- Understanding the two-dimensional coordinate system.
- Setting object dimensions, positions, and fill colors.
- Controlling drawing layers through the order of `window.add()` calls.
- Organizing a Python program with a `main()` function and an entry-point guard.

## Project Structure

```text
.
├── my_drawing.py          # Main drawing program
└── README.md              # Project documentation
└── Chicken_eat_rock.png   # Screenshot of drawing
```
