#Write a lambda function which accepts one number and return true if divisible by 5.
#check number is odd using lambda if num odd return tru otherwise false

Divisible = lambda No1: True if No1%5==0 else False
     
def main():
    No1 = int(input("Enter one number :"))
    Result = Divisible(No1)
    print(Result)

if __name__ == "__main__":
    main()