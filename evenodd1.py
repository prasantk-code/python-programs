# write a python program to print all even nos in one row and all odd nos in one row  between 1 to 100

a=1
print("Even Numbers Are :")
while a<=100:
    if a%2==0:
        print(a,end=",")
    a+=1

a=1
print("\nOdd Numbers Are :")
while a<=100:
    if a%2!=0:
        print(a,end=",")
    a+=1
    
        
