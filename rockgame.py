import random
ans='y'
while ans=='y':
    a=random.choice(["Rock","Paper","Seisor"])
    print(a)
    d={"r":"Rock","s":"Seisor","p":"Paper"}
    b=input("Select Paper/Seisor/Rock (p/s/r)")
    print(d[b])
    while True:
        if a==d[b]:
            print("GAME DRAW....")
            break
        elif a=="Paper" and d[b]=="Rock" or a=="Seisor" and d[b]=="Paper" or a=="Rock" and d[b]=="Seisor":
            print("COMPUTER WIN..")
            break
        else:
            print("YOU WON THE GAME...")
            break
    ans=input("Do You Want To Play More y/n")

    