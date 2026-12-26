# write a program which accepts one number and checks wheather it is palindrome or not.
#Input : 121
#Output : Palindrome

def ChkPalindrom(No):
    Original = No
    Reverse = 0

    while No > 0:
        Digit = No % 10
        Reverse = (Reverse * 10) + Digit
        No = No//10

    return Original == Reverse

def main():
    No = int(input("Enter Number :"))

    Ans = ChkPalindrom(No)

    if Ans == True:
        print("Pllindrome")

    else:
        print("Not Pallindrome")


if __name__ == "__main__":
    main()