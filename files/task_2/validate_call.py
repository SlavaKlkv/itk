from pydantic import validate_call


@validate_call
def multiply(a: int, b: int) -> int:
    """
    Умножение двух целых чисел.
    """
    return a * b
