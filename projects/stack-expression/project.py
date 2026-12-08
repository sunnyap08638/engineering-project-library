"""Evaluates postfix arithmetic expressions with exact rational numbers and reports malformed stack operations."""
from fractions import Fraction
from operator import add, sub, mul, truediv


def analyze(data):
    operators = {"+": add, "-": sub, "*": mul, "/": truediv}
    stack = []
    for token in data["tokens"]:
        if token in operators:
            if len(stack) < 2:
                raise ValueError("missing operand")
            right, left = stack.pop(), stack.pop()
            if token == "/" and right == 0:
                raise ValueError("division by zero")
            stack.append(operators[token](left,right))
        else:
            stack.append(Fraction(token))
    if len(stack) != 1:
        raise ValueError("expression must produce one result")
    return str(stack[0])
