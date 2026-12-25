#write a program which accepts number and check wheather it is prime or not


def ChkPrime(No):
    for i in range(2, No):
        if No % i == 0:
            return True
        else:
            False

def main():
    No=int (input("Enter a number to check whether it is prime or not: "))

    Ans=ChkPrime(No)
    if Ans== True:
        print("No is not prime")
    else:
        print("Number is prime")

if __name__ == "__main__":
    main()