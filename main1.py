def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b
operators = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide
}
def calculate_from_string(expr: str): ""Parses a string like '12 + 5' and calculates the result.""
    try:
        expr = expr.strip()
        parts = expr.split()
        if len(parts) != 3:
            raise ValueError("Invalid format. Use: number operator number")
        num1_str, op, num2_str = parts
        if op not in operators:
            raise ValueError(f"Invalid operator '{op}'. Allowed: {', '.join(operators.keys())}")
        num1 = float(num1_str)
        num2 = float(num2_str)
        result = operators[op](num1, num2)
        return result
    except ValueError as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Unexpected error: {e}"
if __name__ == "__main__":
    user_input = input("Enter calculation (e.g., 12 + 5): ")
    output = calculate_from_string(user_input)
    print("Result:", output)