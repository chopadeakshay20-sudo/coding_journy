
from marvelloustools import *
check_even = lambda no:(no%2==0)
increment=lambda no:no+1
additionx=lambda  a,b :a+b
def main ():
    data=[1,2,3,4,5,6,7,8,9]
    print("input data ",data)

    fdata=list(filterx(check_even,data))
    print("data after filter ",fdata) # 2,4,6,8

    mdata=list(mapx(increment,fdata))
    print("data after map ",mdata) #3,5,7,9

    rdata=list(reducex(additionx,mdata))
    print("data after reduce ",rdata)
if __name__ == "__main__":
    main()