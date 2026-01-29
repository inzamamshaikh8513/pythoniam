num = float(input("Enter your age: "))
if num >= 0:
    if num > 18:
        print("Adult")
    else:
        print("Underage")
else:
    print("Wrong Input")