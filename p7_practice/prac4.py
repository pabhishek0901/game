# fora list of words


words=["donkey","bad"]
with open("file.txt","r") as f:
    c=f.read()
for word in words:
 c=c.replace(word,"#"*len(word))
with open("file.txt","w") as f:
    f.write(c)

# take file.txt out to get o/p