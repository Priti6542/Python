# Write a program which accepts one number and counbt of digits in that number .
#input: 7521
#output: 4

def CountDigit(No):
    count = 0
    while No>0:
        No = No//10
        count = count + 1
    return count

def main():
    No= int(input("Enter NUmber:"))
    Ans = CountDigit(No)
    print("Total digits is :", Ans)

if __name__ == "__main__":
    main()