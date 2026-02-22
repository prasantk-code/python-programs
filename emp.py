import pickle
emp={}
fh=open("d:\\emp12.dat","ab")
n=int(input("How many employee details you want:"))
for i in range (n):
    eno=int(input("Enter Emp no:"))
    nm=input("Enter Name :")
    dept=input("Enter Dept :")
    desig=input("Enter Desig :")
    basic=int(input("Enter Basic :"))
    rec=[nm,dept,desig,basic]
    emp[eno]=rec
    print(emp)
    pickle.dump(emp,fh)
fh.close()
ch=0
while ch!=6:
    print("""
           main menu
          ==========
          1. Display employee list
          2.Add new Employee
          3. Update Employee details
          4. Delete Employee
          5.Search for Employee
          6.Exit............""")
    ch=int(input("Enter your choice:"))
    if ch==1:
        e={}
        fh=open("d:\\emp12.dat","rb")
        try:
            while True:
                e=pickle.load(fh)
                print(e)
        except EOFError:
            fh.close()

        print(emp)
    elif ch==2:
        fh=open("emp12.dat","ab")
        eno=int(input("Enter Emp no:"))
        nm=input("Enter Name :")
        dept=input("Enter Dept :")
        desig=input("Enter Desig :")
        basic=int(input("Enter Basic :"))
        rec=[nm,dept,desig,basic]
        emp[eno]=rec
        pickle.dump(emp,fh)
        fh.close()
    elif ch==3:
        fh=open("emp12.dat","wb")
        eno=int(input("Enter Emp no:"))
        nm=input("Enter Name :")
        dept=input("Enter Dept :")
        desig=input("Enter Desig :")
        basic=int(input("Enter Basic :"))
        rec=[nm,dept,desig,basic]
        emp[eno]=rec
        pickle.dump(emp,fh)
        fh.close()

    elif ch==4:
        fh=open("emp12.dat","wb")
        eno=int(input("Enter Emp no:"))
        if eno in emp:
            res=emp.pop(eno)
            print(res,"Deled")
        else:
            print("No such employee")
        pickle.dump(emp,fh)
        fh.close()
    elif ch==5:
         eno=int(input("Enter Emp no:"))
         if eno in emp:
             print(emp.get(eno))
         else:
             print("no such Employee")
    elif ch==6:
        exit(0)             
        


         



