a = input("Enter value for 'a': ")
b = input("Enter value for 'b': ")

print(f"Before swapping: a = {a}, b = {b}")

a, b = b, a  # Python's elegant way to swap

print(f"After swapping: a = {a}, b = {b}")