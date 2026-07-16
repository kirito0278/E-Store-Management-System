import psycopg2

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
        if choice2 == 1:
            print("\n==============================")
            print("==============================")
            full_name=input("ENTER FULL NAME: ")
            phn_num=int(input("ENTER PHONE NO.: "))
            email=input("ENTER EMAIL: ")
            username=input("ENTER USERNAME: ")
            password=input("ENTER PASSWORD: ")
            confirm_pass=input("ENTER CONFIRM PASSWORD: ")
            address=input("ENTER ADDRESS: ")

        if choice2 == 2:
            username=input("ENTER USERNAME: ")
            password=input("ENTER PASSWORD: ")

            if username.exists() and password.exists(): #not working if just for logic
                print("==============================")
                print("     CUSTOMER DASHBOARD       ")
                print("==============================")
                print("1.VIEW PRODUCTS")
                print("2.SEARCH PRODUCTS")
                print("3.ADD TO CART")
                print("4.CHECKOUT")
                print("5.ORDER HISTORY")
                print("6.PROFILE")
                print("7.LOGOUT")
                choice3 = int(input("\nENTER YOUR RESPONSE(TYPE DIGIT): "))
                if choice == 7:
                    exit()

        if choice2 == 3:
            exit()
    
    if choice == 2:
        print("\n==============================")
        print("==============================")

        print("1.LOGIN")
        print("2.EXIT")

    if choice == 3:
        exit()
        
    else:
        print("WRONG INPUT TRY AGAIN")