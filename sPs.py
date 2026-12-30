import random
usco=0
csco=0
def check(comp,user):
    if comp==user:
        return 0
    if(user==0 and comp==1):
        return -1
    if(user==1 and comp==2):
        return -1
    if(user==2 and comp==0):
        return -1
    return 1

r=int(input("enter a no. round -> "))
c=["Stone","Paper","Scissor"] 
i=1
while(i<=r):      
 print("ROUND NO -->  ",i) 
 user=int(input("enter your choice 0 for stone 1 for paper and 2 for scissor \n"))
 if(user<0 or user>2):
    user=int(input("ENTER from 0,1,2 \n enter your choice 0 for stone 1 for paper and 2 for scissor "))
 comp=random.randint(0,2)
 print("you: ",c[user])
 print("computer: ",c[comp])
 score=check(comp,user)
 if(score==0):
    print("its a draw")
 elif(score==-1):
    csco+=1
    print("you lose")
 else:
    usco+=1
    print("you win")
    
 i=i+1

print(f"final score: you-> {usco} computer-> {csco}")