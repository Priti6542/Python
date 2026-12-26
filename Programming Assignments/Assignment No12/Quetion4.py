# Write a function which accepts one number and prints many numbers starting from 1.

def PrintNumber(No):
    Result = []
    for i in range(1,No+1):
        Result.append(i)
    return Result

def main():
    No = int(input("Enter Number: "))
    Ans = PrintNumber(No)
    print("Numbers are :", Ans)

if __name__ == "__main__":
    main()