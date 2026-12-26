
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

def mapx(task,elements):
    result=[]
    for no in elements:
        ret=task(no)
        result.append(ret)
    return result

def main ():
    data=[1,2,3,4,5,6]
    print("input data ",data)

    fdata=list(filterx(check_even,data))
    print("data after filter ",fdata)

    mdata=list(mapx(increment,fdata))
    print("data after map ",mdata)
if __name__ == "__main__":
    main()