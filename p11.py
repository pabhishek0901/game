food={
    "oil":25,
    "salt":20,
    "noodles":{
        "maggie":10,
        "yippee":15
    }
}
gifts={
    "photo frame":499,
    "teddy":250
}
choice=input("enter detils")
text_name=choice.split(",")
first_item_name=text_name[0].split(" ")[0]
first_item_qua=text_name[0].split(" ")[1]
sec_item_name=text_name[1].split(" ")[0]
sec_item_qua=text_name[1].split(" ")[1]
# print(first_item_name,first_item_qua,sec_item_name,sec_item_qua)

bill=(food[first_item_name]*int(first_item_qua))+(gifts[sec_item_name]*int(sec_item_qua))
print(bill)