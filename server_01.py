import random
from fastmcp import FastMCP

# Create a FastMCP Server Instance
mcp = FastMCP(name="My FastMCP Server")

@mcp.tool
def roll_dice(n_dice: int=1) -> list[int]:
    """Rolls a dice a specified number of times and returns the results in a list."""
    return [random.randint(1,6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(a: int , b:int)-> int:
    """Adds two numbers and returns the result."""
    return a+b

if __name__ == "__main__":
    mcp.run()



