from pyscript import display
from js import prompt



"""
userinput = int(prompt("Enter a number:"))

if userinput > 0:
    display("It is a number")

else:
    print("It is a negative")

"""

"""
light = str(prompt("Enter the color of the stoplight: ")).lower()

if light == "green":
    display("Go")
elif light == "yellow":
    display("Slow down")
elif light == "red":
    display("Stop")
else:
    display("Invalid color")
"""

"""
userinput = int(prompt("Enter a number:"))

if userinput > 0:
    pass #("It is a number")

"""
"""
x = 4
y = 4
z = 8

if x==z and y==z:
    display("x equals to y")
elif x>y and y>z:
    display("y is greater than z")
else:
    display("y is less than z")

"""
Month = str(prompt("Enter month: ")).lower()
day = int(prompt("Enter day: "))

if Month == "december" and day == 15:
    display("Happy Tuesday")
elif Month == "december" and day == 16:
    display("Happy Wednesday")
elif Month == "december" and day == 17:
    display("Happy Thursday")
else: 
    display("Sorry, but this is not a valid date")
