def CheckEven(No):
    return(No%2 == 0)

def Increament(No):
     return No + 1

def filterX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)

        if(Ret == True):
                Result.append(no)
    return Result

def mapX(Task, Elements):
     Result = []
     for no in Elements:
          Ret = Task(no)
          Result.append(Ret)
     return Result

     
def main():
    Data = [1, 2, 3, 4,5,6]

    print("Input Data: ",Data)

    FData = list(filterX(CheckEven, Data))      #first parameter ky kam karaych second kashavr kam karaych
    print("Data After Filter: ",FData)

    MData = list(mapX(Increament, Data))      #first parameter ky kam karaych second kashavr kam karaych
    print("Data After Map: ",MData)

if __name__ == "__main__":
    main()