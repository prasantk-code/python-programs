''' write a python program to accept any no. and find the factorial of a number.

take number=5 or whatever you want.
factorial=120(output) '''

n=int(input("Enter A Number :"))
f=1
while n>0:           #Here we can also write (while n!=0:)
    f=f*n
    n=n-1
print("Factorial =",f)

