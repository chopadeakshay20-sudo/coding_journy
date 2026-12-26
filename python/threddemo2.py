import threading
def demo():
    print("inside demo ",threading.get_ident())
def main():
    print("inside main ",threading.get_ident())
    demo()

if __name__=="__main__":
    main()