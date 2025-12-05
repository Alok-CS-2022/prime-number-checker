while True:
    n = int(input("Enter a number: "))

    if n < 2:
        print(f"{n} is not prime")
    else:
        for i in range(2, n):
            if n % i == 0:
                print(f"{n} is not prime")
                break
        else:
            print(f"{n} is prime")

    while True:
        choice = input("Press 1 to continue or 0 to exit: ")
        if choice == "1":
            break
        elif choice == "0":
            exit()
        else:
            print("Invalid input, try again.")
