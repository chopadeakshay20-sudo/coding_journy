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


#[3,5,7,9]


def reducex(task,elements):
    ret=0

    for no in elements:
        ret = task(ret,no)
        return ret
