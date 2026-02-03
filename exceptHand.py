try:
    # a=int(input("Enter the number here: "))
    # print(a+22)
    with open("vin.txt","r") as f:
        s=f.read()
        print(s)

    
    # -----------------------------------
    fp=open("vin.txt","w")
    st=fp.write("Hey my name is vinay vaja")
    
except Exception as e :
    print("Hey something went wrong in your program " , e)
    
