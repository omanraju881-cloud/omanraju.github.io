def greet(name):
    return f"Hello, {name}! Welcome to GitHub."


def main():
    print("=== My First Python Program ===")
    name = input("Please enter your name: ")
    message = greet(name)
    print(message)


if __name__ == "__main__":
    main()
