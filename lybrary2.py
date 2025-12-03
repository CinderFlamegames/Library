class book:
    def __init__(self, name, pagecount, genre, status, taken, returned):
        self.name = name
        self.pagecount = pagecount
        self.genre = genre
        self.status = status
        self.taken = taken
        self.returned = returned
            
def showbanner():
    print("welcome to The Library of Shangrala")
def reservedlist():
    return []

    
    
           
            
            


def mainmenu():
    print("-------------------------------------")
    #adds item to library
    print("1. dotnate to library")
    #shows avalable items
    print("2. show current library")
    #checks out an item
    print("3. reserve a book")
    #returns an item
    print("4. return a checked out item")
    #views checked out items
    print("5. view reserved items")
    #checks out reserved items
    print("6. checkout currently reserved item(s) or in stock item(s)")
    #saves cart
    print("7. save my reserved items")
    #loads cart
    print("8. load my reserved items")
    #pays for late fee's
    print("9. pay current accrued debt (late fee's)")
    #exits program
    print("10. Exit")
    print("--------------------------------------")
    try:
        userChoice = int(input("Please select which option you wish to do! "))
        if(userChoice < 1 or userChoice > 10):
           print("------------------------------------ ")
           raise ValueError("Invalid reponse! Try again!")
            
        return userChoice
    except ValueError:
        print("----------------------------------------")
        print("Invalid reponse! Try again!")
        mainmenu()

def donation(books):
    userinput = input ("would you like to donate today? Y/N")
    if (userinput == "Y"):

        
        user3 = input("what is the name of your book?")
        user4 = int(input("what is the pagecount of your book?"))
        user5 = input("what is the genre of your book?")
        userask = input(f"to confirm your donation is {user3} with a pagecount of {user4} and is a {user5} book, is this correct? Y/N")
        if (userask == "Y"):
            return [user3, user4, user5, "in"]
        else:
            donation(books)


def showlybrary(books):
    #for each in count book/video
    #print book/video
    #press space to exit
    for n in range(len(books)):
        if(n+1 != 0):
            if (books[n-1].status == "in"):
                print(f"{n+1}, {books[n-1].name}---{books[n-1].pagecount}---{books[n-1].genre}")
            userinput = input("press space to continue")

        else:
            print("there are no books do display at this time")
            userinput = input("press space to continue")





def resurve(books,reserved):
    #for each in count book/video print book/ video + index
    #
    for n in range(len(books)):

        if (books[n-1].status == "in"):
            print(f"{n+1}, {books[n-1].name}---{books[n-1].pagecount}---{books[n-1].genre}")
    userinput = int(input("what book would you like to reserve? by number"))
    if(userinput >= n+1):
        books[userinput-1].status = "reserved"
        print(f"you have reserved {books[n-1].name}.")
        reserved.append(books[n-1])
    else:
        print("invalid responce, returning to main menu")
    ask = input(" would you like to reserve another book? Y/N")
    if (ask == "Y"):
        resurve(books,reserved)

def checkoutbook(books,reserved):
    #for each in count book/video print book/ video + index
    #
    for n in range(len(books)):

        if (books[n-1].status == "in" or books[n-1].status == "reserved"):
            print(f"{n+1}, {books[n-1].name}---{books[n-1].pagecount}---{books[n-1].genre}")
    userinput = int(input("what book would you like to checkout? by number"))
    if(userinput >= n+1):
        books[userinput-1].status = "out"
        from datetime import datetime
        current_date_and_time = datetime.now()
        specific_date = current_date_and_time.date()
        
        print(f"you have checkedout {books[n-1].name} at {specific_date}.")

        books[userinput-1].taken = specific_date
    ask = input(" would you like to checkout another book? Y/N")
    if (ask == "Y"):
        checkoutbook(books,reserved)
    

def returnabook(books):
    for n in range(len(books)):
        if (books[n-1].status == "out"):
            print(f"{n+1}, {books[n-1].name}---{books[n-1].pagecount}---{books[n-1].genre}")
    userinput = int(input("what book would you like to return? by number"))
    if(userinput >= n+1):
        books[userinput-1].status = "in"
        from datetime import datetime
        returndate = datetime.now()
        specific_date = returndate.date()
        print(f"you have returned {books[n-1].name} at {specific_date}.")
        books[userinput-1].returned = specific_date
        
    ask = input(" would you like to return another book? Y/N")
    if (ask == "Y"):
        returnabook(books)


def viewreserved(books):
    for n in range(len(books)):
        if (books[n-1].status == "reserved"):
            print(f"{n+1}, {books[n-1].name}---{books[n-1].pagecount}---{books[n-1].genre}")
    userinput = input("press space to continue")



def savemyreserved():
    print("File created and written to successfully.")


def loadmyreserved():
    print("file loaded successfully")

def fillout(books):
    with open("all.txt", "w") as file:
        for n in range(len(books)):
            file.write(f"{books[n-1].name},{books[n-1].pagecount},{books[n-1].genre},{books[n-1].status},{books[n-1].taken},{books[n-1].returned}")
    
def fillin(books):
    """Read the file line by line and split each line into a list."""
    import os
    file_path = "all.txt"
    all_items = []
    try:
        with open("all.txt", "r") as file:
            for line in file:
                # Remove any newline at the end, then split by commas
                cleaned_line = line.strip()
                if cleaned_line:
                    items = cleaned_line.split(",")
                    all_items = items
                    loadbooks = book(all_items[0], all_items[1], all_items[2], all_items[3], all_items[4], all_items[5])
                    books.append(loadbooks)
    except FileNotFoundError:
        print("Error: The file 'all.txt' was not found.")

def main():
    showbanner()
    books = []
    fillin(books)
    reserved = reservedlist()
    User_input = mainmenu()
    while (User_input !=11):
        if(User_input == 1):
            info = donation(books)
            bookobject  = book(info[0], info[1], info[2], info[3],"na", "na")

            books.append(bookobject)

            User_input = mainmenu()
        elif(User_input == 2):
            showlybrary(books)
            User_input = mainmenu()
        elif(User_input == 3):
            resurve(books,reserved)
            User_input = mainmenu()
        elif (User_input == 4):
            returnabook(books)

            User_input = mainmenu()
        elif (User_input == 5):
            viewreserved(books)
            User_input = mainmenu()
        elif (User_input == 6):
            checkoutbook(books,reserved)
            User_input = mainmenu()
        elif (User_input == 7):
            savemyreserved()
            User_input = mainmenu()
        elif (User_input == 8):
            loadmyreserved()
            User_input= mainmenu()
        elif (User_input == 9):
            class checkout:
                listofdate1= []
                fees = []
                total = []
                from datetime import date, timedelta, datetime

                for n in range(len(books)):

                    if (books[n].taken != "na" and books[n].returned != "na"):
                        myobject = books[n].taken
                        second = books[n].returned



                        date_format = "%Y-%m-%d"
                        date2 = "%Y-%m-%d"

                        # Convert string to datetime object
                        datetime_object = datetime.strptime(myobject, date_format)
                        datetime2 = datetime.strptime(second, date2)

                        # Get Unix timestamp (float) and convert to integer
                        unix_timestamp_int = int(datetime_object.timestamp())
                        unix2 = int(datetime2.timestamp())



                        difference = unix2 - unix_timestamp_int
                        adjustedtotime = difference / 86400
                        listofdate1 = adjustedtotime - 7
                    if (listofdate1 <= 0):
                        print("no late fees have a great day!")
                        User_input = mainmenu
                    else:
                        adjust = listofdate1 * 0.05
                        print(f"your submission was {listofdate1} days late, {adjust} will be added to your fees")
                        fees.append(adjust)
                        for n in range(len(fees)):
                            total = total + [fees[n]]
                            print(f" + {fees[n]}")
                        print("-----------------------------")
                        print(f"total = {total}$")
                        fillout(books)
                        import sys
                        sys.exit() 
           
        elif (User_input == 10):
            fillout(books)
            #print("skibididoo")
            import sys
            sys.exit()  # Exits the program5


main()