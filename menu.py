fd={}
n=int(input("How Many Freinds You Have !"))
for i in range(n):
    nm=input("Enter Name :")
    ph=int(input("Enter Phone Number :"))
    fd[nm]=ph
print("Dictionary Is :",fd)
ch=0

while ch!=6:
    print ('''
            1.Display all friends phone number
            2.Add a new friend phone number
            3.Update friend phone number
            4.Delete a friend
            5.Search for a friend
            6.Exit.........     ''')
    
    ch=int(input("Enter Your Choice"))

    if ch==1:
        print(fd)

    elif ch==2:
        nm=input("Enter Name :")
        ph=int(input("Enter Phone Number :"))
        fd[nm]=ph

    elif ch==3:
        nm=input("Enter Friend Name :")
        ph=int(input("Enter Changed Number :"))
        fd[nm]=ph

    elif ch==4:
        nm=input("Enter Friend Name :")
        res=fd.pop(nm)
        if res==-1:
            print("No Such Freind Found ")
        else:
             print(res,"Deleted")

    elif ch==5:
        nm=input("Enter Name :")
        if nm in fd:
            print(nm,"-",fd[nm])
        else:
            print("No SUch Friend Found ")

    elif ch==6:
        exit(0)
