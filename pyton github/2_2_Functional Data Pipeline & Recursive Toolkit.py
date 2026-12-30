
operations = 0

def fibonacci(n):
    global operations
    operations += 1

    if n <= 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)

def factorial(n):
    global operations
    operations += 1

    if n <= 1:
        return 1

    return n * factorial(n-1)

def recursive_sum(a):
    global operations
    operations += 1

    if not a:
        return 0

    return a[0] + recursive_sum(a[1:])

def binary_search(a, target, low=0, high=None):
    global operations

    if high is None:
        high = len(a) - 1

    operations += 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if a[mid] == target:
        return mid

    if target < a[mid]:
        return binary_search(a, target, low, mid-1)

    return binary_search(a, target, mid+1, high)

def greet(name="Student", message="Welcome"):
    return message + " " + name

def pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: x * 0.90, evens))
    squared = list(map(lambda x: x ** 2, evens))

    return clean, evens, discounted, squared

while True:
    print("\n1 Fibonacci")
    print("2 Factorial")
    print("3 Recursive Sum")
    print("4 Binary Search")
    print("5 Data Pipeline")
    print("0 Exit")

    ch = input("Enter choice: ")

    try:
        if ch == "0":
            break

        elif ch == "1":
            n = int(input("Enter terms: "))
            print([fibonacci(i) for i in range(n)])

        elif ch == "2":
            n = int(input("Enter number: "))
            print(factorial(n))

        elif ch == "3":
            a = list(map(int, input("Enter numbers: ").split()))
            print(recursive_sum(a))

        elif ch == "4":
            a = sorted(map(int, input("Enter sorted numbers: ").split()))
            target = int(input("Enter search value: "))
            print(binary_search(a, target))

        elif ch == "5":
            a = list(map(float, input("Enter numbers: ").split()))
            print(pipeline(a))

        else:
            print("Invalid choice")
            continue

        print(greet(name="Learner"))
        print("Operations:", operations)

    except (ValueError, RecursionError):
        print("Invalid input")
