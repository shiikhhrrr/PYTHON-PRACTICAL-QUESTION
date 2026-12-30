
def prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def factors(n):
    result = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            result.append(d)
            n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result

def armstrong(n):
    digits = str(n)
    return n >= 0 and sum(int(x) ** len(digits) for x in digits) == n

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

while True:
    print("\n1. Prime Check")
    print("2. Prime Factors")
    print("3. Armstrong")
    print("4. Palindrome")
    print("5. GCD and LCM")
    print("6. Number Pyramid")
    print("7. Future Option")
    print("0. Exit")

    try:
        ch = int(input("Enter choice: "))
    except ValueError:
        print("Enter a valid number")
        continue

    if ch == 0:
        break

    elif ch == 1:
        n = int(input("Enter number: "))
        print("Prime" if prime(n) else "Not Prime")

    elif ch == 2:
        n = int(input("Enter number: "))
        print(factors(abs(n)) if n else "Undefined for zero")

    elif ch == 3:
        n = int(input("Enter number: "))
        print("Armstrong" if armstrong(n) else "Not Armstrong")

    elif ch == 4:
        n = input("Enter number: ")
        print("Palindrome" if n == n[::-1] else "Not Palindrome")

    elif ch == 5:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        g = gcd(a, b)
        l = abs(a * b) // g if g else 0
        print("GCD:", g)
        print("LCM:", l)

    elif ch == 6:
        rows = int(input("Enter rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 7:
        pass
        print("Future option")

    else:
        print("Invalid choice")
