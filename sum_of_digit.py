''' write a python program to accept any number and find the sum of digit.

take no. as 453 or 56789 or as ur wish.
output=12 0r something that u will take. '''


n=int(input("Enter A Number :"))

s=0

while n>0:
    r=n%10
    s=s+r
    n=n//10
print("Sum Of Digit :",s)


