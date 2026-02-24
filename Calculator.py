def calculator(): 
    number_1 = input("Enter number ")
    num_1 = float(number_1)
    operation = input("Operator ")
    number_2 = input("Enter number ")
    num_2 = float(number_2)

    if operation == "+":
        print("You're answer is " + str(num_1+num_2))
    elif operation == "-":
        print("You're answer is " + str(num_1-num_2))
    elif operation == "/":
        print("You're answer is " + str(num_1/num_2))
    elif operation == "*":
        print("You're answer is " + str(num_1*num_2)) 
    else:
        print("Use operator as +,-,* or /")

calculator()
    