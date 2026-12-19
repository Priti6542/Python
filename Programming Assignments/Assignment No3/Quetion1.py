def Mult(a,b):
    Mult=a*b
    return Mult

def main():
    a=int(input("Enter the first number: "))
    b=int(input("Enter the second number: "))
    Ans=Mult(a,b)
    print("Multiplication is:",Ans)
if __name__ == "__main__":
    main()

