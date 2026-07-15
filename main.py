while True:
    print("==============================")
    print("           E-STORE            ")
    print("==============================")
    print("          MAIN MENU           ")

    print("1.CUSTOMER")
    print("2.ADMIN")
    print("3.EXIT")

    choice = int(input("\nENTER YOUR RESPONSE(TYPE DIGIT): "))
    if choice == 1:
        print("\n==============================")
        print("==============================")

        print("1.REGISTER")
        print("2.LOGIN")
        print("3.EXIT")

        choice2 = int(input("\nENTER YOUR RESPONSE(TYPE DIGIT): "))
    
    if choice == 2:
        print("\n==============================")
        print("==============================")

        print("1.LOGIN")
        print("2.EXIT")

    if choice == 3:
        exit()
        
    else:
        print("WRONG INPUT TRY AGAIN")