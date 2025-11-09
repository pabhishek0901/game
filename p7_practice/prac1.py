import random
def game():
    print("game is starting")
    score=random.randint(1,100)
    print(score)
    with open("high.txt") as f:
        hisc=f.read()
        if(hisc!=""):
            hisc=int(hisc)
        else:
            hisc=0
    print(f"score is {score}")
    if(score>hisc):
         with open("high.txt","w")as f:
           f.write(str(score))
    return score
game()