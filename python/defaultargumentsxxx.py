def area(radius=10.5,pi=3.14):
    result=None

    result=pi*radius*radius

    return result

def main():
    ans=area()
    print(ans)

    ans=area(20.5)
    print(ans)

    ans=area(20.5,7.5)
    print(ans)

    ans=area(pi=7.5,radius=10.5)
    print(ans)
if __name__ =="__main__":
    main()