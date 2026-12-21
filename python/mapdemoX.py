checkeven = lambda no:(no%2==0)

increment=lambda no:(no+1)

def main():
    data=[1,2,3,4,5,6]
    print("input data :",data)
    fdata=list(filter(checkeven,data))
    print("data after filter :",fdata)

    mdata=list(map(increment,fdata))
    print("data affter map :",mdata)



if __name__ == "__main__":
    main()