fd={}
n=int(input("How many friends you"))
for i in range(n):
    nm=input("Enter friends name:")
    ph=int(input("Enter phone number:"))
    fd[nm]=ph
    print("Dictionsry is:",fd)
ch=0
while ch!=6:
    print(""" 
          1. Display all friends
          2.Add a new Friend
          3.Modify a frind pnone number
          4.Delete a friend
          5.Search a friend
          6.exit """)
    ch=int(input("Enter you choice"))
    if ch==1:
        print(fd)
    elif ch==2:
        nm=input("Enter friend name")
        ph=int(input("Enter phone number"))
        fd[nm]=ph
    elif ch==3:
        nm=input("Enter friend nsmr")
        ph=int(input("Enter changed phone number"))
        fd[nm]=ph
    elif ch==4:
        nm=input("Enter frien name")
        res=fd.pop(nm)
        if res==-1:
            print("no such friend")
        else:
            print(res,"deleted")
    elif ch==5:
        nm=input("enter nsme ")
        if nm in fd:
            print(nm,"-",fd[nm])
        else:
            print("no such friend")
    elif ch==6:
        break
        print("Thank you for using this prog....11")