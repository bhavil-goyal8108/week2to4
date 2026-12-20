try:
    age = int(input("enter your age: "))
except ValueError:
    print("Please enter a valid whole number")
else:
    print(f"Your are {age} years old")