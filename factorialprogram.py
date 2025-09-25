def factorial(n):
    """Calculate the factorial of a non-negative integer n."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

if __name__ == "__main__":
    try:
        number = int(input("Enter a non-negative integer: "))
        print(f"Factorial of {number} is {factorial(number)}")
    except ValueError as e:
        print(f"Error: {e}")

# This program calculates the factorial of a given non-negative integer.
# It prompts the user for input and displays the result.
