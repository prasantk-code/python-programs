def sum_of_digit():
    s=0
    
    
    while n>0:
        r=n%10
        s=s+r
        n=n//10

n=int(input("Enter A Number :"))
print("sum of digits :",s)

sum_of_digit()
