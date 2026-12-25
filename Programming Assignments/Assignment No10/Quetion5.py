#Write a program which accepts one number and print all odd number till that numbers 

def Odd(No):
    Result= list()
    for i in range(1,No+1,2):
        Result.append(i)
    return Result

def main():
    No = int(input("Enter a number: "))
    Ans = Odd(No)
    print("Odd Number till No Are:", Ans)

if __name__ == "__main__":
    main()