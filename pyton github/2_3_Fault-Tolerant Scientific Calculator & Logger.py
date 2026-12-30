
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(op, x, y=None):

    if op == "+":
        return x + y

    elif op == "-":
        return x - y

    elif op == "*":
        return x * y

    elif op == "/":
        return x / y

    elif op == "pow":
        return x ** y

    elif op == "sqrt":
        if x < 0:
            raise NegativeSqrtError("Negative square root")
        return math.sqrt(x)

    elif op == "log":
        return math.log(x)

    elif op == "sin":
        return math.sin(math.radians(x))

    elif op == "cos":
        return math.cos(math.radians(x))

    elif op == "tan":
        return math.tan(math.radians(x))

    else:
        raise ValueError("Invalid operation")

while True:
    print("\n+ - * / pow sqrt log sin cos tan history exit")
    op = input("Enter operation: ").lower()

    if op == "exit":
        break

    try:
        if op == "history":
            for item in history:
                print(item)
            continue

        x = float(input("Enter first value: "))

        if op in ["+", "-", "*", "/", "pow"]:
            y = float(input("Enter second value: "))
        else:
            y = None

        result = calculate(op, x, y)

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except (ValueError, NegativeSqrtError, OverflowError) as e:
        print("Error:", e)

    else:
        record = f"{op}: {result}"
        history.append(record)
        print("Result:", result)

    finally:
        print("Audit: Calculation completed")
