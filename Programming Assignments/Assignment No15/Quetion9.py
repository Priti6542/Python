# Using Reduce Accept list of number and return product of all elements
 
from functools import reduce

Multiplication = lambda A,B: A*B

def main():
    Data=[1,2,3,4,5]
    RData = reduce(Multiplication, Data)
    print("Multiplication is :", RData)

if __name__ == "__main__":
    main()