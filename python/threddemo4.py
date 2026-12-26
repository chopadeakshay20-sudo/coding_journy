import threading
def demo():
    print("inside demo ",threading.get_ident())
def hello():
    print("inside hello ",threading.get_ident())
def main():
    print("inside main ",threading.get_ident())
    t1=threading.Thread(target=demo)
    t2=threading.Thread(target=hello)
    
    t1.start()
    t2.start()

if __name__=="__main__":
    main()