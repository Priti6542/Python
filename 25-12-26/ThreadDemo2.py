import threading

def Demo():
    print("Inside Demo: ",threading.get_ident())

def main():
    print("Inside Main: ",threading.get_ident())    # Id of main thread
    Demo()

if __name__ == "__main__":
    main()