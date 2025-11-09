import random
computer=random.choice([-1,1,0])
your_choice=input("enter a choice: ")
choice={"s":0,"w":-1,"g":1}
reverse_dic={0:"snake",-1:"water",1:"gun"}
you=choice[your_choice]
print(f"you = {reverse_dic[you]}\ncomputer = {reverse_dic[computer]}")

if(computer==you):
    print("draw")
else:
    if(computer==-1 and you ==0):
        print("you win")
    elif(computer==-1 and you ==1):
        print("you lose")
    elif(computer==1 and you ==0):
        print("you lose")
    elif(computer==1 and you ==-1):
        print("you win")
    elif(computer==0 and you ==-1):
        print("you lose")
    elif(computer==0 and you ==1):
        print("you win")