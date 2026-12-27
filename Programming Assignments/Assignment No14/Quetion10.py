
def GreatestNo(No1, No2, No3):
    if No1>No2 and No1>No3:
        # print("Numer first is greater ")
        return No1
    elif No2>No3:
        # print("Second Number is Greater")
        return No2
    else:
        # print("Third Number is greater")
        return No3

def main():
    No1 = int(input("Enter First Number :"))
    No2 = int(input("Enter Second Number:"))
    No3 = int(input("Enter Third Number:"))

    Result = GreatestNo(No1, No2, No3)

    if Result == No1:
        print("Number first is greater")
    elif Result == No2:
        print("Number second is Greater")
    else:
        print("Number Third is greater")



if __name__ == "__main__":
    main()