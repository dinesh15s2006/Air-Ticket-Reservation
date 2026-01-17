import mysql.connector
db=mysql.connector.connect(host='localhost',user='root',password='123456',database='airline')
cur=db.cursor()
print("*_WELCOME_*")
print("-=-AIR TICKET RESERVATION-=-")
def flights():
    global cur
    print("_=_- WE HAVE THE FOLLOWING AIRLINES -_=_")
    query1="select * from flights"
    cur.execute(query1)
    data=cur.fetchall()
    for i in data:
        print(i[0],i[1],i[2],i[3],i[4])
def customer():
    global cur
    print(">_< PLEASE ENTER THE FOLLOWING DETAILS >_<")
    L=[]
    ans="Y"
    while ans=='Y' or ans=='y':
        NAME=input("ENTER YOUR NAME:")
        L.append(NAME)
        DOB=input("ENTER YOUR DATE OF BIRTH:")
        L.append(DOB)
        AGE=int(input("ENTER YOUR AGE:"))
        L.append(AGE)
        SEX=input("ENTER YOUR SEX(F/M):")
        L.append(SEX)
        SOURCE=input("ENTER THE SOURCE:")
        L.append(SOURCE)
        DESTINATION=input("ENTER YOUR DESTINATION:")
        L.append(DESTINATION)
        DOJ=input("ENTER YOUR DATE OF JOURNEY:")
        L.append(DOJ)
        CI=input("CUSTOMER ID(PHONE NUMBER):")
        L.append(CI)
        query2 = "INSERT INTO CUSTOMER (NAME,DATE_OF_BIRTH, AGE, SEX, SOURCE, DESTINATION, DATE_OF_JOURNEY,CUSTOMER_ID) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
        cur.execute(query2,L)
        db.commit()
        print("RECORDS ADDED")
        ans=input("DO YOU WANT TO ADD MORE RECORDS?(Y/N):")
def ticketbooking():
    global cur
    L1=[]
    print("__GOOD THINGS COME TO THOSE WHO BOOK FLIGHTS__")
    print(">_< PLEASE ENTER THE FOLLOWING DETAILS >_<")
    name=input("ENTER YOUR NAME:")
    print("WE HAVE THE FOLLOWING AIRLINES EVERYDAY")
    query1="select * from flights"
    cur.execute(query1)
    data=cur.fetchall()
    for i in data:
        print(i[0],i[1],i[2],i[3],i[4])
    print("PLEASE ENTER A VALID SOURCE AND DESTINATION IN BLOCK LETTERS")
    source=input("ENTER THE SOURCE:")
    destination=input("ENTER YOUR DESTINATION:")
    ans="Y"
    while ans=='Y' or ans=='y':
        if source=='DELHI' or destination=='CHENNAI':
            print("WE HAVE THE FOLLOWING AIRLINES WHICH WILL BE TAKING OFF FROM DELHI")
            print("1.DELTA")
            print("2.SINGAPORE AIRLINES")
            air=input("ENTER YOUR AIRLINE NAME:")
            if air=="DELTA" or air=="delta":
                print("_-_ THANK YOU FOR CHOOSING DELTA _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.12000")
                print("2.FIRST CLASS -Rs.10000")
                print("3.ECONOMY CLASS -Rs.8000")
                print("4.BASIC ECONOMY CLASS -Rs.7000")
                classes=input("ENTER YOUR CHOICE:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))
                if classes=="BUSINESS CLASS" or classes=="business class":
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=12000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=10000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=8000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=7000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
            elif air=="SINGAPORE AIRLINES" or air=="singapore airlines":
                print("_-_ THANK YOU FOR CHOOSING SINGAPORE AIRLINES _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.25000")    
                print("2.FIRST CLASS -Rs.20000")
                print("3.ECONOMY CLASS -Rs.18000")
                print("4.BASIC ECONOMY CLASS -Rs.16000")
                classes=input("ENTER YOUR CHOICE:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))
                if classes=="BUSINESS CLASS" or classes=="business class":
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=25000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=20000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=18000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=16000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
            else:
                print("SORRY INVALID CHOICE")
                air=input("CHOOSE YOUR AIRLINE NAME:")
            ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
        elif source=='BENGALARU' or destination=='TRICHY':
            print("WE HAVE THE FOLLOWING AIRLINES WHICH WILL BE TAKING OFF FROM DELHI")
            print("1.DELTA")
            print("2.INDIGO")
            air=input("ENTER YOUR AIRLINE NAME:")
            if air=="DELTA" or air=="delta":
                print("_-_ THANK YOU FOR CHOOSING DELTA _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.12000")
                print("2.FIRST CLASS -Rs.10000")
                print("3.ECONOMY CLASS -Rs.8000")
                print("4.BASIC ECONOMY CLASS -Rs.7000")
                classes=input("ENTER YOUR CHOICE:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))    
                if classes=="BUSINESS CLASS" or classes=="business class":
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=12000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=10000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=8000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=7000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
                ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
            elif air=="INDIGO" or air=="indigo":
                print("_-_ THANK YOU FOR CHOOSING INDIGO _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.10000")    
                print("2.FIRST CLASS -Rs.8000")
                print("3.ECONOMY CLASS -Rs.6000")
                print("4.BASIC ECONOMY CLASS -Rs.5000")
                classes=input("ENTER YOUR CHOICE:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))
                if classes=="BUSINESS CLASS" or classes=="business class":
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=10000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=8000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=6000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=5000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
                ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
            else:
                print("SORRY INVALID CHOICE")
                air=input("CHOOSE YOUR AIRLINE NAME:")
        elif source=='GOA' or destination=='PUDUCHERRY':
            print("WE HAVE THE FOLLOWING AIRLINES WHICH WILL BE TAKING OFF FROM DELHI")
            print("1.EMIRATES")
            print("2.SINGAPORE AIRLINES")
            air=input("ENTER YOUR AIRLINE NAME:")
            if air=="EMIRATES" or air=="emirates":
                print("_-_ THANK YOU FOR CHOOSING EMIRATES _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.20000")    
                print("2.FIRST CLASS -Rs.15000")
                print("3.ECONOMY CLASS -Rs.11000")
                print("4.BASIC ECONOMY CLASS -Rs.10000")
                classes=input("ENTER YOUR CHOICE NAME:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))
                if classes=="BUSINESS CLASS" or classes=="business class" :
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=20000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=15000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=11000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=10000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
                ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
            elif air=="SINGAPORE AIRLINES" or air=="singapore airlines":
                print("_-_ THANK YOU FOR CHOOSING SINGAPORE AIRLINES _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.25000")    
                print("2.FIRST CLASS -Rs.20000")
                print("3.ECONOMY CLASS -Rs.18000")
                print("4.BASIC ECONOMY CLASS -Rs.16000")
                classes=input("ENTER YOUR CHOICE:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))
                if classes=="BUSINESS CLASS" or classes=="business class":
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=25000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=20000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=18000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=16000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
                ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
        elif source=='MUMBAI' or destination=='BENGALARU':
            print("WE HAVE THE FOLLOWING AIRLINES WHICH WILL BE TAKING OFF FROM DELHI")
            print("1.EMIRATES")
            print("2.VISTARA")
            air=input("ENTER YOUR AIRLINE NAME:")
            if air=="EMIRATES" or air=="emirates":
                print("_-_ THANK YOU FOR CHOOSING EMIRATES _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.20000")    
                print("2.FIRST CLASS -Rs.15000")
                print("3.ECONOMY CLASS -Rs.11000")
                print("4.BASIC ECONOMY CLASS -Rs.10000")
                classes=input("ENTER YOUR CHOICE NAME:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))
                if classes=="BUSINESS CLASS" or classes=="business class" :
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=20000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=15000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=11000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=10000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
                ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
            elif air=="VISTARA" or air=="vistara":
                print("_-_ THANK YOU FOR CHOOSING VISTARA _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.16000")    
                print("2.FIRST CLASS -Rs.14000")
                print("3.ECONOMY CLASS -Rs.12000")
                print("4.BASIC ECONOMY CLASS -Rs.10000")
                classes=input("ENTER YOUR CHOICE:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))
                if classes=="BUSINESS CLASS" or classes=="business class":
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=16000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=14000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=12000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=10000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
                ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
        elif source=='HYDERABAD' or destination=='SRINAGAR':
            print("WE HAVE THE FOLLOWING AIRLINES WHICH WILL BE TAKING OFF FROM DELHI")
            print("1.INDIGO")
            print("2.VISTARA")
            air=input("ENTER YOUR AIRLINE NAME:")
            if air=="INDIGO" or air=="indigo":
                print("_-_ THANK YOU FOR CHOOSING INDIGO _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.10000")    
                print("2.FIRST CLASS -Rs.8000")
                print("3.ECONOMY CLASS -Rs.6000")
                print("4.BASIC ECONOMY CLASS -Rs.5000")
                classes=input("ENTER YOUR CHOICE:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))
                if classes=="BUSINESS CLASS" or classes=="business class":
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=10000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=8000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=6000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=5000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
                ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
            elif air=="VISTARA" or air=="vistara":
                print("_-_ THANK YOU FOR CHOOSING VISTARA _-_")
                print("-=- WE HAVE THE FOLLOWING CLASSES FOR YOU -=-")
                print("1.BUSINESS CLASS -Rs.16000")    
                print("2.FIRST CLASS -Rs.14000")
                print("3.ECONOMY CLASS -Rs.12000")
                print("4.BASIC ECONOMY CLASS -Rs.10000")
                classes=input("ENTER YOUR CHOICE:")
                pcount=int(input("ENTER THE NUMBER OF PASSANGER:"))
                if classes=="BUSINESS CLASS" or classes=="business class":
                    print("YOU HAVE OPTED FOR THE HIGHEST LUXURY CLASS")
                    amount=16000*pcount
                elif classes=="FIRST CLASS" or classes=="first class":
                    print("YOU HAVE OPTED FOR THE LUXURY CLASS")
                    amount=14000*pcount
                elif classes=="ECONOMY CLASS" or classes=="economy class":
                    print("YOU HAVE OPTED FOR THE COMFORTABLE CLASS")
                    amount=12000*pcount
                elif classes=="BASIC ECONOMY CLASS" or classes=="basic economy class":
                    print("YOU HAVE OPTED FOR THE BASIC CLASS")
                    amount=10000*pcount
                else:
                    print("SORRY INVALID CHOICE")
                    classes=input("ENTER YOUR CHOICE:")
                ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
            else:
                print("SORRY INVALID CHOICE")
                air=input("CHOOSE YOUR AIRLINE NAME:")  
        else:
            print("SORRY YOU HAVE ENTERED A INVALID CHOICE")
            source=input("ENTER THE SOURCE:") 
            destination=input("ENTER YOUR DESTINATION:")
    cus_id=input("YOUR CUSTOMER ID(PHONE NO):")
    print("TICKET COST=",amount)
    print("%_% HAVE A HAPPY JOURNEY %_%")
    L1.append(name)
    L1.append(air)
    L1.append(classes)
    L1.append(pcount)
    L1.append(source)
    L1.append(destination)
    L1.append(amount)
    L1.append(cus_id)
    query3="INSERT INTO BOOKING(NAME,AIRLINE,CLASS,NUMBER_OF_PASSANGER,SOURCE,DESTINATION,AMOUNT,CUSTOMER_ID) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"
    cur.execute(query3,L1)
    db.commit()
    print("RECORDS ADDED")
def luggage_bill():
    global cur
    L2=[]
    cus_id=input("YOUR CUSTOMER ID(PHONE NO):")
    name=input("ENTER YOUR NAME:")
    print("*_* AIRLINES AVAILABLE *_*")
    print("1.DELTA")
    print("2.EMIRATES")
    print("3.INDIGO")
    print("4.SINGAPORE AIRLINES")
    print("5.VISTARA")
    air=input("ENTER YOUR AIRLINE NAME:")
    if air=="DELTA" or air=="delta":
        print("_-_ THANK YOU FOR CHOOSING DELTA _-_")
        print("-=- WE HAVE THE FOLLOWING PRICES FOR YOUR LUGGAGE -=-")
        print("1. PRICE FOR 5KG- Rs.1800")
        print("2. PRICE FOR 10KG- Rs.3400")
        print("3. PRICE FOR 15KG- Rs.5000")
        lugg=int(input("ENTER YOUR LUGGAGE WEIGHT IN KG(5/10/15:)"))
        lugg_count=int(input("ENTER NUMBER OF LUGGAGE:"))
        if lugg==5:
            amt=lugg_count*1800
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==10:
            amt=lugg_count*3400
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==15:
            amt=lugg_count*5000
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
    elif air=="EMIRATES" or air=="emirates":
        print("_-_ THANK YOU FOR CHOOSING DELTA _-_")
        print("-=- WE HAVE THE FOLLOWING PRICES FOR YOUR LUGGAGE -=-")
        print("1. PRICE FOR 5KG- Rs.1500")
        print("2. PRICE FOR 10KG- Rs.3000")
        print("3. PRICE FOR 15KG- Rs.4000")
        lugg=int(input("ENTER YOUR LUGGAGE WEIGHT IN KG(5/10/15:)"))
        lugg_count=int(input("ENTER NUMBER OF LUGGAGE:"))
        if lugg==5:
            amt=lugg_count*1500
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==10:
            amt=lugg_count*3000
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==15:
            amt=lugg_count*4000
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
    elif air=="INDIGO" or air=="indigo":
        print("_-_ THANK YOU FOR CHOOSING DELTA _-_")
        print("-=- WE HAVE THE FOLLOWING PRICES FOR YOUR LUGGAGE -=-")
        print("1. PRICE FOR 5KG- Rs.1420")
        print("2. PRICE FOR 10KG- Rs.2845")
        print("3. PRICE FOR 15KG- Rs.3800")
        lugg=int(input("ENTER YOUR LUGGAGE WEIGHT IN KG(5/10/15:)"))
        lugg_count=int(input("ENTER NUMBER OF LUGGAGE:"))
        if lugg==5:
            amt=lugg_count*1420
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==10:
            amt=lugg_count*2845
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==15:
            amt=lugg_count*3800
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
    elif air=="SINGAPORE AIRLINES" or air=="singapore airlines":
        print("_-_ THANK YOU FOR CHOOSING DELTA _-_")
        print("-=- WE HAVE THE FOLLOWING PRICES FOR YOUR LUGGAGE -=-")
        print("1. PRICE FOR 5KG- Rs.2900")
        print("2. PRICE FOR 10KG- Rs.4800")
        print("3. PRICE FOR 15KG- Rs.6000")
        lugg=int(input("ENTER YOUR LUGGAGE WEIGHT IN KG(5/10/15:)"))
        lugg_count=int(input("ENTER NUMBER OF LUGGAGE:"))
        if lugg==5:
            amt=lugg_count*2900
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==10:
            amt=lugg_count*4800
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==15:
            amt=lugg_count*6000
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
    elif air=="VISTARA" or air=="vistara":
        print("_-_ THANK YOU FOR CHOOSING DELTA _-_")
        print("-=- WE HAVE THE FOLLOWING PRICES FOR YOUR LUGGAGE -=-")
        print("1. PRICE FOR 5KG- Rs.1800")
        print("2. PRICE FOR 10KG- Rs.3400")
        print("3. PRICE FOR 15KG- Rs.5200")
        lugg=int(input("ENTER YOUR LUGGAGE WEIGHT IN KG(5/10/15):"))
        lugg_count=int(input("ENTER NUMBER OF LUGGAGE:"))
        if lugg==5:
            amt=lugg_count*1800
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==10:
            amt=lugg_count*3400
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
        if lugg==15:
            amt=lugg_count*5200
            print("THE PRICE FOR YOUR LUGGAGE:",amt)
    else:
        print("SORRY INVALID CHOICE")
        air=input("CHOOSE YOUR AIRLINE NAME:")
    L2.append(cus_id)
    L2.append(name)
    L2.append(air)
    L2.append(lugg_count)
    L2.append(lugg)
    L2.append(amt)
    query4="INSERT INTO LUGGAGE(CUSTOMER_ID,NAME,AIRLINE,LUGGAGE_COUNT,LUGGAGE_WEIGHT_IN_KG,AMOUNT) VALUES ( %s, %s, %s, %s, %s, %s)"
    cur.execute(query4,L2)
    db.commit()
    print("RECORDS ADDED")
    query1="select * from LUGGAGE"
def food_menu():
    global cur
    L=[]
    query5="select * from foodmenu"
    cur.execute(query5)
    data1=cur.fetchall()
    for i in data1:
        print(i)
    cus_id=input("YOUR CUSTOMER ID(PHONE NO):")
    name=input("ENTER YOUR NAME:")
    food=input("WHAT YOU LIKE TO ORDER?:")
    amt=0
    ANS='Y'
    while ANS=='Y' or ANS=='y':
        if food=="PANNER FRIED RICE" or food=="pannner fried rice":
            qnt=int(input("ENTER YOUR QUNATITY REQUIRED:"))
            amt+=345*qnt
            print("YOUR ORDER AMOUNT IS:",amt)
        elif food=="CURD RICE" or food=="curd rice":
            qnt=int(input("ENTER YOUR QUNATITY REQUIRED:"))
            amt+=280*qnt
            print("YOUR ORDER AMOUNT IS:",amt)
        elif food=="BEVERAGES" or food=="beverages":
            qnt=int(input("ENTER YOUR QUNATITY REQUIRED:"))
            amt+=240*qnt
            print("YOUR ORDER AMOUNT IS:",amt)
        elif food=="BURGER" or food=="burger":
            qnt=int(input("ENTER YOUR QUNATITY REQUIRED:"))
            amt+=320*qnt
            print("YOUR ORDER AMOUNT IS:",amt)
        elif food=="SANDWICH" or food=="sandwich":
            qnt=int(input("ENTER YOUR QUNATITY REQUIRED:"))
            amt+=310*qnt
            print("YOUR ORDER AMOUNT IS:",amt)
        else:
            print("SORRY INVALID CHOICE")
            food=input("WHAT YOU LIKE TO ORDER?:")
        ANS=input("DO YOU WANT TO ORDER MORE (Y/N)?:")    
    L.append(cus_id)
    L.append(name)
    L.append(food)
    L.append(amt)
    query="insert into FOOD_BILL(CUSTOMER_ID,NAME,FOOD,AMOUNT) values( %s, %s, %s, %s )"
    cur.execute(query,L)
    db.commit()
    data=cur.fetchall()
    for i in data:
        print(i)
    
def total_amt():
    global cur
    L2 = []
    s = 0
    cus_id=input("YOUR CUSTOMER ID(PHONE NO):")
    # Query for food bill
    query1 = "SELECT AMOUNT FROM FOOD_BILL WHERE CUSTOMER_ID = " + cus_id
    cur.execute(query1)
    data1 = cur.fetchone()
    if data1:
        s += data1[0]
    else:
        print("CUSTOMER ID GIVEN IS NOT FOUND IN FOOD BILL")
    # Query for luggage bill
    query2 = "SELECT AMOUNT FROM LUGGAGE WHERE CUSTOMER_ID = " + cus_id
    cur.execute(query2)
    data2 = cur.fetchone()
    if data2:
        s += data2[0]
    else:
        print("CUSTOMER ID GIVEN IS NOT FOUND IN LUGGAGE BILL")
    # Query for flight booking bill
    query3 = "SELECT AMOUNT FROM BOOKING WHERE CUSTOMER_ID = " + cus_id
    cur.execute(query3)
    data3 = cur.fetchone()
    if data3:
        s += data3[0]
    else:
        print("CUSTOMER ID GIVEN IS NOT FOUND IN TICKET BILL")
    L2.append(cus_id)
    L2.append(data1[0])  # Append the actual amount from data1
    L2.append(data2[0])  # Append the actual amount from data2
    L2.append(data3[0])  # Append the actual amount from data3
    L2.append(s)
    query4 = "insert into TOTAL_AMOUNT(CUSTOMER_ID,FOOD_BILL,LUGGAGE_BILL,FLIGHT_BILL,TOTAL_AMOUNT) VALUES ( %s, %s, %s, %s, %s)"
    cur.execute(query4, L2)
    db.commit()
    query="select * from TOTAL_AMOUNT where CUSTOMER_ID = " + cus_id
    cur.execute(query)
    f=cur.fetchall()
    for i in f:
        print(i[0],i[1],i[2],i[3],i[4])
### MAIN PROGRAM ###
print("1.TO VIEW AIRLINES")
print("2.TO ENTER CUSTOMER DATA")
print("3.FLIGHT TICKET AMOUNT ")
print("4.FOR FOOD BILL")
print("5.FOR LUGGAGE BILL")
print("6.TOTAL AMOUNT")
print("7.EXIT")
ans='Y'
while ans=='Y' or ans=='y':
    ch=int(input("ENTER YOUR CHOICE:"))
    if ch==1:
        flights()
    elif ch==2:
        customer()
    elif ch==3:
        ticketbooking()
    elif ch==4:
        food_menu()    
    elif ch==5:
        luggage_bill()
    elif ch==6:
        total_amt()
    elif ch==7:
        break
    else:
        print("SORRY INVALID CHOICE")
        ch=int(input("ENTER YOUR CHOICE:"))
    ans=input("DO YOU WANT TO CONTINUE (Y/N)?:")
