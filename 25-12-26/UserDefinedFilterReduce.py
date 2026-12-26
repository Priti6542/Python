def CheckEven(No):
    return(No%2 == 0)

def Increament(No):
     return No + 1

def Addition(A,B):
     return A+B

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

#[# 3,5,7,9]
def reduceX(Task, Elements):
     Ret = 0

     for no in Elements:
          Ret = Task(Ret,no)
     return Ret
          
     
     
def main():
    Data = [1, 2, 3, 4,5,6,7,8,9]

    print("Input Data: ",Data)

    FData = list(filterX(CheckEven, Data))      #first parameter ky kam karaych second kashavr kam karaych
    print("Data After Filter: ",FData)          # 2,4,6,8

    MData = list(mapX(Increament, Data))      #first parameter ky kam karaych second kashavr kam karaych
    print("Data After Map: ",MData)            # 3,5,7,9

    RData = reduceX(Addition, MData)
    print("Data After reduce: ",RData)


if __name__ == "__main__":
    main()