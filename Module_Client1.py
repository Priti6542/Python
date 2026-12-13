import Arithmatic 

def main():
    Value1 = int(input("Enter First Number: "))
    Value2 = int(input("Enter Second Number: "))

    Ans =  Arithmatic.Addition(Value1 , Value2)
    print("Addition is :", Ans)

    Ans =  Arithmatic.Substraction(Value1 , Value2)
    print("Substraction is :", Ans)

if __name__ == "__main__":        
    main()