print("Select your ride:")
print("1. Bike")
print("2. Car")
choice = int(input("Enter your choice: "))
if choice == 1:
    print("What type of bike?")
    print("1. Scooty")
    print("2. Scooter")
    choice2 = int(input("Enter your choice: "))
    if choice2 == 1:
        print("You selected Scooty.")
    else:
        print("You selected Scooter.")
elif choice == 2:
    print("What type of car?")
    print("1. Sedan")
    print("2. XUV")
    choice3 = int(input("Enter your choice: "))
    if choice3 == 1:
        print("You selected Sedan.")
    else:
        print("You selected XUV.")
else:
    print("Invalid choice. Please select either 1 or 2.")
