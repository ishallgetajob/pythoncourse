# Ask the user for their birth year and the current year.

# Calculate their approximate age.
# Then display the result in years, months, and days, using 365 days per year and 30 days per month.

birth_year = int(input("enter your birth year:"))
current_year = int(input("enter your current year:"))

age = current_year - birth_year

years = age
months = years*12
days = years*365

print("Age in years:",years)
print("Age in months:",months)
print("Age in days:",days)


