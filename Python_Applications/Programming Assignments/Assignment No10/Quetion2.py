#program which accept two numbers and prints their sum

def Sum(No1,No2):
    Result=No1+No2
    return Result

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))
    Ans = Sum(No1, No2)
    print("Sum of two numbers is :", Ans)

if __name__ == "__main__":
    main()