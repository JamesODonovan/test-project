def greet(name: str) -> str:
    return "Hello, " + name

def add(a: int, b: int) -> int:
    """Add two numbers together and return the result."""
    return a + b
def main():
    result = add(1, 2)
    message = greet("cinnamonroll")
    print(message)
    print(result)

if __name__ == "__main__":
    main()

