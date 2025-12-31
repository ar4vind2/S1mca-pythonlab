'''s = input("Enter a string: ")
f_char = s[0]
new_string = f_char + s[1:].replace(f_char, '$')
print("Modified string:", new_string)

s = input("Enter a string: ")
s = s[-1] + s[1:-1] + s[0] if len(s) > 1 else s
print(s)

numbers = list(map(int, input("Enter numbers: ").split()))
odd_numbers = [num for num in numbers if num % 2 != 0]
print(odd_numbers)
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
biggest = a
smallest = a
if b > biggest:
    biggest = b
if b < smallest:
    smallest = b
if c > biggest:
    biggest = c
if c < smallest:
    smallest = c
print("Biggest number:", biggest)
print("Smallest number:", smallest)
def fibonacci(n):
    fib_series = []
    a, b = 0, 1
    for i in range(n):
        fib_series.append(a)
        a, b = b, a + b
    return fib_series

n = int(input("Enter the number of Fibonacci terms: "))
if n <= 0:
    print("Please enter a positive number.")
else:
    result = fibonacci(n)
    print("First", n, "Fibonacci numbers:", result)
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter a number: "))
if num < 0:
    print("Factorial is not defined for negative numbers.")
else:
    result = factorial(num)
    print(f"Factorial of {num} is: {result}")
n = int(input("Enter the value of N: "))
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(i * j, end=" ")
    print()
s = input("Enter a string: ")
freq = {}
for char in s:
    if char != " ":
        if char in freq:
            freq[char] = freq[char] + 1
        else:
            freq[char] = 1
print("Frequency:")
for char in freq:
    print(char, ":", freq[char])
s = input("Enter a string: ")
if s.endswith("ing"):
    result = s + "ly"
else:
    result = s + "ing"
print("Result:", result)
words = input("Enter words (separated by space): ").split()
max_length = 0
for word in words:
    if len(word) > max_length:
        max_length = len(word)
print("Length of longest word:", max_length)
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()
for i in range(4, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()
area_square    = lambda side: side ** 2
area_rectangle = lambda length, width: length * width
area_triangle  = lambda base, height: 0.5 * base * height

side = float(input("Enter side length of square: "))
print(f"Area of square: {area_square(side)}\n")
length = float(input("Enter length of rectangle: "))
width  = float(input("Enter width of rectangle: "))
print(f"Area of rectangle: {area_rectangle(length, width)}\n")
base   = float(input("Enter base of triangle: "))
height = float(input("Enter height of triangle: "))
print(f"Area of triangle: {area_triangle(base, height)}")'''
print("=== (a) Positive Numbers ===")
nums = [int(x) for x in input("Enter integers (space-separated): ").split()]
positive = [x for x in nums if x > 0]
print("Positive list:", positive)
print("\n=== (b) Squares of N numbers ===")
n = int(input("Enter N: "))
squares = [i**2 for i in range(1, n+1)]
print("Squares:", squares)
print("\n=== (c) Vowels in word ===")
word = input("Enter a word: ").lower()
vowels = [c for c in word if c in 'aeiou']
print("Vowels:", vowels)
print("\n=== (d) Ordinal values ===")
word2 = input("Enter a word: ")
ordinals = [ord(c) for c in word2]
print("Ordinal values:", ordinals)