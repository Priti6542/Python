# lamda function using reduce() which accept list of numbers and return the minimum element 

from functools import reduce

Minimum = lambda A,B : B if A>B else A 

def main():
    Data = [1,2,3,4,5]

    RData = reduce(Minimum,Data)
    print("Minimum number is :",RData)

if __name__ == "__main__":
    main()

