import Arithmatic as AR

def main():
    Value1 = int(input("Enter First Number: "))
    Value2 = int(input("Enter Second Number: "))

    Ans =  AR.Addition(Value1 , Value2)
    print("Addition is :", Ans)

    Ans =  AR.Substraction(Value1 , Value2)
    print("Substraction is :", Ans)

if __name__ == "__main__":        
    main()