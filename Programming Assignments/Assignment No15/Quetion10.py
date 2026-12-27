
Even = lambda Data: Data % 2 == 0

def main():
    Data = [1,2,3,4,5]

    FData = list(filter(Even,Data))
    print("even numbers are:", FData)
    print("Count of Even numbers are: ",len(FData))

if __name__ == "__main__":
    main()