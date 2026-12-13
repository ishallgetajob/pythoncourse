# Ask the user to enter a number of seconds.

# Convert it into:
# - Hours
# - Minutes
# - Remaining seconds

sec = int(input("enter the time in seconds: "))
hr = sec // 3600 #quotient of sec/3600
remaining = sec%3600 #remainder of sec/3600

min = remaining//60 #mathi aako remainder / 60 ko quotient
sec = remaining % 60 #remainder of above result


print(f"{hr} hr\t{min} mins\t{sec} seconds")