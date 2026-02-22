import random
n=random.randrange(1,50)
while True:
    g=int(input("Enter your guess number(1-50):"))
    if g<n:
        print("too low!")
    elif g>n:
        print("too high")
    else:
        print("computer generated number",n)
        print("congratulation you guess the number",g)
        break
