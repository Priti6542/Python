#Multiplication Using lambda

Multiplication =lambda No1, No2: No1 * No2

def main():
    No1 = int(input("Enter First NUmber :"))
    No2 = int(input("Enter Second Number:"))
    Result = Multiplication(No1, No2)
    print("Multiplication is: ",Result)


if __name__ == "__main__":
    main()