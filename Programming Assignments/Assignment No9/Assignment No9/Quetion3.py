# Write a program to accept one number and prints sqaure of that number 
#Input:5 
#Output:25

def Square(No):
    Result=No*No
    return Result

def main():
    No = int(input("Enter Number:"))
    Ans=Square(No)
    print("Square Of Number is: ", Ans)

if __name__ == "__main__":
    main()