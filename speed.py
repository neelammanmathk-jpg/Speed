# Program to calculate speed

distance = float(input("Enter distance: "))
time = float(input("Enter time: "))

if time > 0:
    speed = distance / time
    print("Speed =", speed, "m/s")
else:
    print("Time must be greater than zero!")
