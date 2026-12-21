def checkeven(no):
    return (no%2==0)


def main():
    data=[1,2,3,4,5,6]
    print("input data :",data)
    fdata=list(filter(checkeven,data))
    print("data after filter :",fdata)



if __name__ == "__main__":
    main()