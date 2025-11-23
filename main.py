from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Server")

@mcp.tool
def add(a:int,b:int):
    """
Add two integers and return their sum.

This function takes two integer arguments and returns their arithmetic sum.
It is lightweight and does not perform type coercion; both inputs are expected
to be integers.

Parameters
----------
a : int
    First addend.
b : int
    Second addend.

Returns
-------
int
    The sum of a and b.
"""
    return a + b

@mcp.tool
def sub(a:int,b:int):
    """
    Subtract two integers and return the difference.

    Parameters
    ----------
    a : int
        The minuend.
    b : int
        The subtrahend.

    Returns
    -------
    int
        The difference of a and b.
    """
    return a - b

@mcp.tool
def mult(a:int,b:int):
    """
    Multiply two integers.

    Parameters
    ----------
    a : int
        The first integer to multiply.
    b : int
        The second integer to multiply.

    Returns
    -------
    int
        The product of a and b.
    """
    return a * b

@mcp.tool
def div(a:int,b:int):
    """Divide two integers and return the quotient.

    Performs true division of a by b and returns the result as a float.
    Intended for integer inputs but will work for any numeric types that
    support the division operator.

    Args:
        a (int): Dividend.
        b (int): Divisor.

    Returns:
        float: The result of a / b.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    return a / b

@mcp.tool
def random_number(min_value:int = 1,max_value:int=100):
    """
    Return a random integer between min_value and max_value (inclusive).

    Parameters
    ----------
    min_value : int, optional
        Lower bound of the random range (inclusive). Defaults to 1.
    max_value : int, optional
        Upper bound of the random range (inclusive). Defaults to 100.

    Returns
    -------
    int
        A randomly selected integer n such that min_value <= n <= max_value.

    Raises
    ------
    TypeError
        If min_value or max_value is not an int.
    ValueError
        If min_value > max_value.
    """
    return random.randint(min_value,max_value)


@mcp.resource("info://server")
def server_info():
    """
    Provides information about the Simple Calculator Server.

    Returns
    -------
    dict
        A dictionary containing server name, version, and available operations.
    """
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "tools": ["add", "sub", "mult", "div", "random_number"],
        "author":"Saurav Sabu"
    }
    return json.dumps(info,indent=2)

if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)