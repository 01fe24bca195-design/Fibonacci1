# Program to calculate the sum of the first n Fibonacci numbers using a for loop

n = 10   # change this value to any n you want

a, b = 0, 1
total = 0

print("Fibonacci series:")
for _ in range(n):
    print(a, end=" ")
    total += a
    a, b = b, a + b

print("\nSum of first", n, )