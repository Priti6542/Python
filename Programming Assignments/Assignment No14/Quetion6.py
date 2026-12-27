#check number is odd using lambda if num odd return tru otherwise false

Odd = lambda No1: True if No1%2!=0 else False
     
def main():
    No1 = int(input("Enter one number :"))
    Result = Odd(No1)
    print(Result)

if __name__ == "__main__":
    main()