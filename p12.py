questions=[{
    "question":"1. what to do in morning",
    "option":["drinking","eating","meditate"],
    "correct":2
},
{
    "question":"2. what to do in night",
    "option":["sleep","eating","meditate"],
    "correct":0
}]
score=0
for i in questions:
    print(i["question"])
    print(i["option"])
    ans=int(input("enter answer:"))
    if ans==i["correct"]:
        score+=1
print(score)