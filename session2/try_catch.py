n = int(input("Enter a number: "))

for i in range(0, n):
    num = int(input(f"Enter number {i}: "))
    try:
        a = n / num
        print(f"10 / {num} = {10 / num}")
    except Exception:
        print("Cannot divide by zero!")
    finally:
        print("This will always execute")
