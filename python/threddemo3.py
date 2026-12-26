import threading
def demo():
    print("inside demo ",threading.get_ident())
def main():
    print("inside main ",threading.get_ident())
    t1=threading.Thread(target=demo)
    t1.start()

if __name__=="__main__":
    main()