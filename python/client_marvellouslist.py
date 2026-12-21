import marvellouslist
def main():
    data=[]

    size=int(input("enter number of elements : "))
    print("please enter the elements :  ")
    for i in range(size):
        no = int(input())
        data.append(no)
    marvellouslist.summation(data)
    answer=marvellouslist.summation(data)
    print("summation is :",answer)
if __name__ =="__main__":
    main()