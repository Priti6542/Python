from Arithmatic import Addition,Substraction

def main():
    Value1 = int(input("Enter First Number: "))
    Value2 = int(input("Enter Second Number: "))

    Ans = Addition(Value1 , Value2)
    print("Addition is :", Ans)

    Ans = Substraction(Value1 , Value2)
    print("Substraction is :", Ans)

if __name__ == "__main__":        
    main()