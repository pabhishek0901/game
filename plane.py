plane={
    "101":{"location":"del to hyd","seats":2},
    "102":{"location":"mum to hchennai","seats":5}
}
def main():
    
    book={}
    def booking(flight,seat):
            sea=plane.get(flight)
            if sea["seats"]>0:
                sea["seats"]=sea["seats"]-seat
                book[flight]={"location":sea["location"],"seat":seat}
            else:
                print("no flight")
    while True:
        print("-"*20)
        print("1.show flights\n2.book flight\n3.view booking\n4.exit")
        print("-"*20)


        choice=int(input("enter number"))
        if choice==1:
            print(plane)
        elif choice==2:
            flight=input("flight")
            seat=int(input())
            booking(flight,seat)
        elif choice==3:
            print(book[flight],"book")
        elif choice==4:
            break
main()