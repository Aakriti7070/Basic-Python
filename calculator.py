# while True:
#     # Taking numeric inputs
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     operation = input("Enter operator (+, -, *, /): ")

#     # Performing the calculation
#     if operation == "+":
#         print("The sum is:", num1 + num2)
#     elif operation == "-":
#         print("The subtract result is:", num1 - num2)
#     elif operation == "*":
#         print("The multiply result is:", num1 * num2)
#     elif operation == "/":
#         if num2 != 0:
#             print("The divide result is:", num1 / num2)
#         else:
#             print("Error: Cannot divide by zero!")
#     else:
#         print("Invalid sign!")

#     # Asking the user if they want to continue
#     repeat = input("Do you want to continue? (y/n): ").lower()
    
#     if repeat == "n":
#         print("End of Solving !!!")
#         break 


def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0: return "Error"
    return a / b

# --- THIS IS THE FIX ---
if __name__ == "__main__":
    # Python only sees this part if you run calculator.py directly.
    # It IGNORES this part when you import it into run.py.
    num1, num2 = 10, 5
    print(f"Addition: {add(num1, num2)}")
    print(f"Subtraction: {subtract(num1, num2)}")
    print(f"Multiplication: {multiply(num1, num2)}")
    print(f"Division: {divide(num1, num2)}")