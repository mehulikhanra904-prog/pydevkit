import re

_NUMBER = re.compile(r"\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*")


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a / b


def calculate(expression: str) -> float:
    """Evaluate a sum of products, applying equal-precedence operators left to right."""
    total = 0.0
    term = 0.0
    operator = "+"
    pos = 0
    first = True
    while True:
        match = _NUMBER.match(expression, pos)
        if not match:
            raise ValueError("Invalid expression.")
        value = float(match.group(1))
        if operator == "*":
            term = multiply(term, value)
        elif operator == "/":
            term = divide(term, value)
        else:
            total = add(total, term)
            term = value if operator == "+" else subtract(0.0, value)

        pos = match.end()
        if pos == len(expression):
            if first:
                raise ValueError("Use an expression such as 20+80.")
            return add(total, term)
        operator = expression[pos]
        if operator not in "+-*/":
            raise ValueError("Invalid expression.")
        first = False
        pos += 1
