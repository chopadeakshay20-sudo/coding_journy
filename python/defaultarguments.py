def area(radius,pi):
    result=None

    result=pi*radius*radius

    return result

def main():
    ans=area(10.5,3.14)
    print(ans)

    ans=area(pi=3.14,radius=10.5)
    print(ans)
if __name__ =="__main__":
    main()