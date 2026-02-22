import random
choices=["rock","scissor","paper"]  
cpuscore=myscore=0
while True:
    cpu=random.choice(choices)
    player=input("Slect rock/paper/scissor:")    
    if cpu==player:
        print("Match Tie")  
    elif player=="scissor":
        if cpu=="rock":
            print("Computer Wins") 
            cpuscore+=1
        else:
            print("You Wins")   
            myscore+=1
    elif player=="paper":
        if cpu=="scissor":
            print("Computer Wins")  
            cpuscore+=1
        else:
            print("You Wins")   
            myscore+=1
    elif player=="rock":
        if cpu=="paper":
            print("Computer Wins") 
            cpuscore+=1
        else:
            print("You Wins")   
            myscore+=1
    else:
        if player=="end":
            print("|| The Final Score as follows ||") 
            print("The Computer Score is :",cpuscore)
            print("Your Score is :",myscore)
            break
        
        