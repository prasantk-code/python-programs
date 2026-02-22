def sum(a,b):
    print("Sum Of 2 Numbers :",a+b)
def sub(a,b):
    print("substraction of two numbers :",a-b)
def mul(a,b):
    print("multiplication of two numbers :",a*b)
def div(a,b):
    print("division of two numbers :",a/b)


while True:
    x=int(input("Enter 1st Number :"))
    y=int(input("Enter 2nd Number :"))


    print('''

                                                           MAIN MENU
                                                          ===========
                                                          1.Add Two Numbers.....
                                                          2.Subtract Two numbers.....
                                                          3.Multiply Two Numbers......
                                                          4.Divide Two Numbers.......
                                                          5.Exit........        ''')



    ch=int(input("Enter your choice :"))
    if ch==1:
        sum(x,y)
    elif ch==2:
        sub(x,y)
    elif ch==3:
        mul(x,y)
    elif ch==4:
        div(x,y)
    elif ch==5:
        exit(0)



        
