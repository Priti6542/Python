# lamda function using reduce() which accept list of numbers and return the maximum element 

from functools import reduce

Maximum = lambda A,B : A if A>B else B 

def main():
    Data = [1,2,3,4,5]

    RData = reduce(Maximum,Data)
    print("Maximum number is :",RData)

if __name__ == "__main__":
    main()
