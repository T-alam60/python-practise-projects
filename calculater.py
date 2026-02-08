try:
    a = int(input("Enter youer first number "))
    b= int(input("Enter youer sec number "))

    print("what king of operation you want to perform. press + for adition \n press - for subtraction \n press / for divivsion \n press * for multiplication \n for modulce % ")

    o = input("Enter operation:")

    match o:
        case "+":
            print(f"the result is {a+b}")
        
        case "-":
            print(f"the result is {a-b}")
        
        case "*":
            print(f"the result is {a*b}")
        
        case "/":
            print(f"the result is {a/b}")
        
        case "%":
            print(f"the result is {a%b}")
        case default:
            print("There was an error")
except Exception as e:
    print("Enter a valid values of a and b")
        