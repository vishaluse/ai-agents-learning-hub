"""The only tool this agent can execute."""

from operator import add, mul, sub

OPERATIONS = {"add": add, "subtract": sub, "multiply": mul}


def calculate(operation: str, a: int, b: int) -> int:
    """Apply one of the allowed operations to two integers."""
    if not isinstance(operation, str) or operation not in OPERATIONS:
        raise ValueError("Choose add, subtract, or multiply.")
    if type(a) is not int or type(b) is not int:
        raise ValueError("Both operands must be integers.")
    return OPERATIONS[operation](a, b)
