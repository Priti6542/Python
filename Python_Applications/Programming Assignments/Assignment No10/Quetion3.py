#Function Which accept one number and print factorial of that number

def Factorial(No):
    Result = 1
    for i in range(1, No + 1):
        Result *= i
    return Result

def main():
        No = int(input("Enter a number: "))
        Ans = Factorial(No)
        print("Factorial of", No, "is:", Ans)

if __name__ == "__main__":
        main()