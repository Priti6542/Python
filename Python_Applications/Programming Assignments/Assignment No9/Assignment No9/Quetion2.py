# Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(a,b):
    if a > b:
        return a
    elif b > a:
        return b

def main():
    a=10
    b=20
    Result = ChkGreater(a, b)

    print("Greater Number is :", Result)

if __name__ == "__main__":
    main()
