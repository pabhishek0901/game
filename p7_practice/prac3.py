word="donkey"

with open("file.txt","r") as f:
    c=f.read()
newcontent=c.replace(word,"######")
with open("file.txt","w") as f:
    f.write(newcontent)

# take file.txt out to get o/p