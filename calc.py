while True:
    n1=int(input("enter first number: "))
    n2=int(input("enter second number: "))
    print("1.sum(+)")
    print ("2.sub(-)")
    print("3.mult(*)")
    option= input("enter an option: ")
    if option=="1" or option=="+":
        result=n1+n2
        print("{0}+{1}={2}".format(n1,n2,result))
    elif option=="2" or option=="-":
        result=n1-n2
        print("{0}-{1}={2}".format(n1,n2,result))
    elif option=="3" or option=="*":
        result=n1*n2
        print("{0}*{1}={2}".format(n1,n2,result))
    else:
        print("invalid option")
        
        
