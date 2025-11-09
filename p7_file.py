import random
def game():
    print("your game is starting")
    score=random.randint(1,100)
    print(f"here is {score}")
    with open("p7_file1.txt") as f:
        highscore=f.read()
        if(highscore!=""):
            highscore=int(highscore)
        else:
            highscore=0
    print(f"score is {score}")
    if(score>highscore ):
        with open("p7_file1.txt","w") as f:
            f.write(str(score))
    return score
game()