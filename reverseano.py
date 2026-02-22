''' W.A.P program to accept any number and display the reverse of a number.

take no=453
output=354 '''

n=int(input("Enter A Number :"))
s=0
while n>0:
    r=n%10
    s=(10*s)+r
    n=n//10
print("Reverse Number :",s)

