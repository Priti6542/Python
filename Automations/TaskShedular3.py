import schedule
import datetime
import time

def Display():
    print("Jay Ganesh...")

def main():
    print("Inside Task Shedular: ",datetime.datetime.now() )

    schedule.every(5).seconds.do(Display)
    #Wait

if __name__ == "__main__":
    main()