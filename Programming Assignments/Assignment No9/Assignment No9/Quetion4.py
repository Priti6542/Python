#Write a program which accepts one number and print cube of that number

def Cube(No):
    Result=No*No*No
    return Result

def main():
    No = int(input("Enter Number:"))
    Ans= Cube(No)
    print("Cube of the number is :", Ans)


if __name__ == "__main__":
    main()
