from arithematic import addition,substraction

def main():
    value1=int(input("enter first number:"))
    value2=int(input("enter second number:"))

    ans=addition(value1,value2)
    
    print("addition is :",ans)

    ans =substraction(value1,value2)
        
    print("substraction  is :",ans)
    

if __name__ == "__main__":
    main()