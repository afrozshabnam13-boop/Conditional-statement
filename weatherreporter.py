city=input("Enter your city name:")
temp=float(input("Enter the temperature:"))

if temp > 35:
    print("It is very hot")

if temp > 25:
    print("warm")
else:
    print("take your jacket")

if temp > 35:
    print("scroching hot")
elif temp > 25:
    print("warm and sunny")
elif temp > 15:
    print("cool and breezy")
else :
    print("weather too cold ,stay warm!")


import calendar
import datetime

print("city name:",city)
print("current date and time:",datetime.datetime.now())
print("calendar for the current year:",calendar.calendar(datetime.datetime.now().year))
