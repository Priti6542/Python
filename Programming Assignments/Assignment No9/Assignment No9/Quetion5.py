# write a program which accepts one number and checks whether it is divisible by 3 and 5

def Isdivisible(No):
    if No % 3 == 0 and No % 5 == 0:
        return True
    else:
        return False


def main():
    No = int(input("Enter Number: "))
    Ans = Isdivisible(No)
    if Ans == True:
        print("Number is divisible by 3 and 4:")
    else:
        print("Number is not divisible")

if __name__ == "__main__":
    main()