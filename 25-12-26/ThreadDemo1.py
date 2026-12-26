import threading

def main():
    print("Inside Main: ",threading.get_ident())    # Id of main thread

if __name__ == "__main__":
    main()