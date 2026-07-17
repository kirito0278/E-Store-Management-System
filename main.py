# IMPORTED MODULE TO CONNECT WITH POSTGRESQL
import psycopg2

connection = psycopg2.connect(
    host="localhost",
    database="E_Store",
    user="postgres",
    password="sql123",
    port="5432"
)

cursor = connection.cursor()


class Estore:
    def details(self):
        full_name=input("ENTER FULL NAME: ")
        phn_num=input("ENTER PHONE NO.: ")
        email=input("ENTER EMAIL: ")
        username=input("ENTER USERNAME: ")
        password=input("ENTER PASSWORD: ")
        confirm_pass=input("ENTER CONFIRM PASSWORD: ")
        address=input("ENTER ADDRESS: ")

obj=Estore()

while True:
    print("*"*30)
    print("           E-STORE            ")
    print("*"*30)
    print("          MAIN MENU           ")
    print("1.CUSTOMER")
    print("2.ADMIN")
    print("3.EXIT")

    choice = int(input("\nENTER YOUR RESPONSE(TYPE DIGIT): "))
    if choice == 1:
        print("="*30)
        print("1.REGISTER")
        print("2.LOGIN")
        print("3.EXIT")

        choice2 = int(input("\nENTER YOUR RESPONSE(TYPE DIGIT): "))
        if choice2 == 1:
            print("="*30)
            obj.details()
            print("="*30)

        if choice2 == 2:
            username=input("ENTER USERNAME: ")
            password=input("ENTER PASSWORD: ")

            cursor.execute("SELECT * FROM Customer WHERE username=%s AND pass=%s",(username, password))
            user=cursor.fetchone()

            if user:
                while True:
                    print("\n==============================")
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
                    if choice3 == 7:
                        break
        if choice2 == 3:
            exit()
    
    if choice == 2:
        print("\n==============================")
        print("==============================")

        print("1.LOGIN")
        print("2.EXIT")

    if choice == 3:
        exit()