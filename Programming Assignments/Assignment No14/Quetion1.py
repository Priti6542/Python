# Write a lambda function which accept one number and returns square of that numbers 

Square = lambda No : (No*No)

def main():
    No = int(input("Enter Number :"))
    Result = Square(No)
    print("Square of number is :", Result)

if __name__ == "__main__":
    main()