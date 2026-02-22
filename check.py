L=eval(input("Enter A List:"))
N=int(input("Enter A Number You Want to Find:"))

if N in L:
    Position=L.index(N)
    print("The number is found at index:",Position)
else:
    print("Sorry the number is not present in the list.")




    
   

    
