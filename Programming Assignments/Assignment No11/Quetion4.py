# Write a program which accepts one number and prints reverse of that number.
# Input: 123
#Output: 321

def Reverse(No):
    revNo = 0

    while No > 0:
        revNo = revNo*10 + No%10

        No = No//10

    return revNo

def main():
    No = int(input("Enter Number:"))
    Ans = Reverse(No)
    print("Reverse number is :", Ans)

if __name__ == "__main__":
    main()