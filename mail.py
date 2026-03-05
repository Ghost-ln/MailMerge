

from datetime import datetime
hour = datetime.now().hour

if hour <= 12:
    greeting = "Good Morning"
elif hour <=18 :
    greeting = " Good Afternoon"
else : 
    greeting = " Good Evening "

with open("Users.txt","r") as User:
    with open("message.txt","r") as info :
        body = info.read()
        for i in User:
            sent = greeting + " , " + i + "  " +  body #.strip() is a string method that removes extra spaces from the beginning and end of a string

            with open(i.strip() +".txt","w") as File:
                File.write(sent)



