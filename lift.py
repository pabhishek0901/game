floors=6
move=[2,3,0]
current=0

def main(move):
    move=5-move
    for i in range(floors):
        if i==move:
                    print("@ |  *  | ")
        else:
            print("@ |     | ")
    print("lift stop\n")

for i in move:
    print("lift simulate")
    main(i)