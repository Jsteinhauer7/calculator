def add(a, b):
    return a + b

def subtrtact(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: can't divide by 0"
    return a / b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input, please enter a number.")

while True:
    print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Quit")
    choice = input("Choose an operation: ")

    if choice == "5":
        break
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice.")
        continue

    a = get_number("Enter the first number: ")
    b = get_number("Enter the second number: ")

    if choice == "1":
        print(f"Result: {add(a, b)}")
    elif choice == "2":
        print(f"Result: {subtrtact(a, b)}")
    elif choice == "3":
        print(f"Result: {multiply(a, b)}")
    elif choice == "4":
        print(f"Result: {divide(a, b)}")