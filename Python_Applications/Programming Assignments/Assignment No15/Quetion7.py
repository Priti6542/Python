# Using filter() accept list of strings  and return list of strings having length is greated than 5.

Length = lambda Data:  len(Data) >5
       
def main():
    Str = ["Pune" , "Shirur", "Pimple Saudagar","PCMC"]

    FData = list(filter(Length, Str))

    print("Data is :",FData)

if __name__ == "__main__":
    main()