import functools 
def checkeven(no):
    return (no%2==0)

def increment(no):
    return (no+1)

def addition (no):
    return(no+1)
def main():
    data=[1,2,3,4,5,6]
    print("input data :",data)
    fdata=list(filter(checkeven,data))
    print("data after filter :",fdata)

    mdata=list(map(increment,fdata))
    print("data affter map :",mdata)

    rdata=functools.reduce(addition,mdata)
    print("data affter reduce mdaata :",rdata)
if __name__ == "__main__":
    main()