#check number is even using lambda if num ecven return tru otherwise false

Even = lambda No1: True if No1%2==0 else False
     

def main():
    No1 = int(input("Enter one number :"))
    Result = Even(No1)
    print(Result)


if __name__ == "__main__":
    main()