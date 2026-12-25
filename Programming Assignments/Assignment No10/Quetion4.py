#write a program which accepts one nuber and print all even number till that number

def Even(No):
    Result = list()
    for i in range(2, No + 1, 2):
        Result.append(i)
    return Result

def main():
    No = int(input("Enter a number: "))
    Ans = Even(No)
    print("Even Number till No Are:", Ans)

if __name__ == "__main__":
        main()