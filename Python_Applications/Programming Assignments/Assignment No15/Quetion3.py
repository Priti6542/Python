# Write a lambda function using filter( which accept list of numbers and return list of even numbers)

Odd= lambda Data:Data%2 != 0
    
def main():
    Data = [1,2,3,4,5,6]
    print("Data is :",Data)

    FData = list(filter(Odd,Data))
    print("Odd numbers are :", FData)


if __name__ == "__main__":
    main()