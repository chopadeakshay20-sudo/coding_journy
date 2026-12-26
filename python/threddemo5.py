
def sumeven(no):
    sum=0
    for i in  range(2,no,2):
        sum=sum+i
    print("sum of even element",sum)
def sumodd(no):
    sum=0
    for i in  range(1,no,2):
        sum=sum+i
    print("sum of odd element",sum)
def main():
    sumeven(900000000)
    sumodd(900000000)
if __name__=="__main__":
    main()