ct = input("Enter your ct:")
temp = float(input("Enter your temperature:"))
print("Your temp is", temp)
print("Your ct is", ct)

#Conditional statements
if temp > 35:
    print("Its very hot today!")    

if temp > 25:
    print("Its hot")
else:
    print("Bring a jacket before going outside today!")
    
if temp > 35:
    print("Scorching hot")
elif temp > 25:
    print("Its a warm and sunny day.")
elif temp > 15:
    print("Cool and Breezy")
else:
    print('Its cold outside')
    
#date and calendar
import datetime
import calendar

now = datetime.datetime.now()
print("The date now is", now)

print(calendar.calendar(now.year))
print(now.year)

            
            
                