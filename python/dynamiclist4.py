def summation (values):
    sum = 0
    for x in values:
        sum=sum+x
    print("summatioon",sum)
    

def main():
    data=[]

    size=int(input("enter number of elements : "))
    print("please enter the elements :  ")
    for i in range(size):
        no = int(input())
        data.append(no)
    summation(data)
if __name__ =="__main__":
    main()