import basic
import scientfic
import history

while True:
    print("Choose your operation: ")
    print("1.ADDITION")
    print("2.SUBTRACTION")
    print("3.MULTIPLICATION")
    print("4.DIVISION")
    print("5.SQAURE")
    print("6.CUBE")
    print("7.SQAURE ROOT")
    print("8.FACTORIAL")
    print("9.SINE")
    print("10.COSINE")
    print("11.history")
    print("12.Exit")

    try:
        operation = int(input("Enter your operation(1 To 12): "))
    except ValueError:
        print("Please Enter valid Number")
        continue

    if operation == 1:
        a=float(input("Enter The First value: "))
        b=float(input("Enter The Second value: "))
        print("The addition is: ",basic.add(a,b))
        history.add_history (f"{a} + {b}={basic.add(a,b)}")

    elif operation==2:
        a=float(input("Enter The First value: "))
        b=float(input("Enter The Second value: "))
        print("The subtraction is: ",basic.subtraction(a,b))
        history.add_history(f"{a} - {b}= {basic.subtraction(a,b)}")

    elif operation==3:
        a=float(input("Enter The First value: "))
        b=float(input("Enter The Second value: "))
        print("The mutliplication is: ",basic.multiplication(a,b))
        history.add_history(f"{a} * {b}= {basic.multiplication(a,b)}")

    elif operation==4:
        try:
            a=float(input("Enter The First value: "))
            b=float(input("Enter The Second value: "))
            print("The division is: ",basic.division(a,b))
            history.add_history(f"{a} / {b}= {basic.division(a,b)}")
        except ValueError:
            print("Please Enter valid number")
            continue
        except ZeroDivisionError:
            print("Cannot divide by zero")
            continue

    elif operation==5:
        try:
            n=float(input("Enter your value: "))
            print("The square is: ",scientfic.square(n))
            history.add_history(f"{n}\u00b2 = {scientfic.square(n)}")
        except ValueError:
            print("Please enter valid number")
            continue

    elif operation==6:
        try:
            n=float(input("Enter your value: "))
            print("The cube is: ",scientfic.cube(n))
            history.add_history(f"{n}\u00b3= {scientfic.cube(n)}")
        except ValueError:
            print("Please enter valid number")
            continue

    elif operation==7:
        try:
            n=float(input("Enter your value: "))
            print("The square root is: ",scientfic.square_root(n))
            history.add_history(f"√{n}= {scientfic.square_root(n)}")
        except ValueError:
            print("Please Enter a non-negative integer")
            continue

    elif operation ==8:
        try:
            n=int(input("Enter your value: "))
            if (n<0):
                print("Enter a non-negative integers!")
                continue
            print("The factorail is: ",scientfic.factorial(n))
            history.add_history(f"{n}!= {scientfic.factorial(n)}")
        except ValueError:
            print("please enter a valid non-negative integers")
            continue    

    elif operation==9:
        ang=float(input("Enter your value: "))
        print("The sine angle is: ",scientfic.sine(ang))
        history.add_history(f"sin{ang}= {scientfic.sine(ang)}")

    elif operation==10:
        ang=float(input("Enter your value: "))
        print("The cosine angle is: ",scientfic.cosine(ang))
        history.add_history(f"cosine{ang}= {scientfic.cosine(ang)}")

    elif operation ==11:
        history.show_history()
    
    elif operation==12:
        print("THANK YOU FOR USING SMART CALCULATOR!")
        break
    else:
        print("Invalid operation. Try again")






