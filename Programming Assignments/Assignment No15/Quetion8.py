# Using filter() accept list of Number  and return divisible by 3 and 5

Divisible = lambda Data: Data%5 == 0 and Data%3==0
       
def main():
    Data = [15,5,25,20,10,30,45]

    FData = list(filter(Divisible, Data))

    print("Data is :",FData)

if __name__ == "__main__":
    main()