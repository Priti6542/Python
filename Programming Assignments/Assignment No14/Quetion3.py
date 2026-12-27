#lambda function return maxiumum number 
MaximumNum = lambda No1 ,No2: No1 if No1 > No2 else No2

def main():
    No1 = int(input("Enter First Number:"))
    No2 = int(input("Enter second Number:"))
    Ans = MaximumNum(No1, No2)
    print("Maximum Number :", Ans)

if __name__ == "__main__":
    main()