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