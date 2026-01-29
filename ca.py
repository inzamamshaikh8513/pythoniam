number = int(input("Enter a number: "))

print(f"Number to be checked: {number}")

if number > 50:
    print("This is greater than 50")
    # Nesting the even/odd check inside the 'greater than 50' block
    if number % 2 == 0:
        print("This is an even number")
    else:
        print("This is an odd number")
else:
    print("This is 50 or less")
    # Repeating the check for numbers <= 50
    if number % 2 == 0:
        print("This is an even number")
    else:
        print("This is an odd number")
