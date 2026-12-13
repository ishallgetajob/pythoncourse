#Take temperature in Celsius from the user and convert it into Fahrenheit. Formula: F = (C × 9/5) + 32.

cel=input("enter the temperature in Celsius: ")
cel = float(cel)

far = (cel*9/5)+32
print("your temprature in fahrenheit is", far)