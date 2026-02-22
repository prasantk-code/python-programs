# write a program to increment the elements of a list with a number

L=eval(input("enter a list:"))
N=int(input("enter a number:"))
for i in range (len(L)):
    L[i]+=N
print("New list:",L)
