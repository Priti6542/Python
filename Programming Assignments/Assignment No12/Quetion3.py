# Write a program which accept two number and print addition ,sunstraction, multiplication and divisio

def Addition(No1 , No2):
    Result = 0
    Result = No1 + No2
    return Result 

def Substraction(No1 , No2):
    Result = 0
    Result = No1 - No2
    return Result 

def Multiplication(No1 , No2):
    Result = 0
    Result = No1 * No2
    return Result 

def Division(No1 , No2):
    Result = 0
    Result = No1 / No2
    return Result 

def main():
    No1=int(input("Enter First Numbare:"))
    No2=int(input("Enter Second Number:"))

    Ans = Addition(No1, No2)
    print("Addition is :", Ans)

    Ans = Substraction(No1, No2)
    print("Substraction is  is :", Ans)

    Ans = Multiplication(No1, No2)
    print("Multiplication is :", Ans)

    Ans = Division(No1, No2)
    print("Division is :", Ans)
                

if __name__ == "__main__":
    main()