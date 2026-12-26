
def check_even(no):
    return (no%2==0)

def increment(no):
    return no+1

def filterx(task,elements):
    result=[]
    for no in elements:
        ret=task(no)

        if (ret==True):
            result.append(no)
    return result


def addition(a,b):
    return a+b



def mapx(task,elements):
    result=[]
    for no in elements:
        ret=task(no)
        result.append(ret)
    return result


#[3,5,7,9]


def reducex(task,elements):
    ret=0

    for no in elements:
        ret = task(ret,no)
        return ret

def main ():
    data=[1,2,3,4,5,6,7,8,9]
    print("input data ",data)

    fdata=list(filterx(check_even,data))
    print("data after filter ",fdata) # 2,4,6,8

    mdata=list(mapx(increment,fdata))
    print("data after map ",mdata) #3,5,7,9

    rdata=list(reducex(addition,mdata))
    print("data after reduce ",rdata)
if __name__ == "__main__":
    main()