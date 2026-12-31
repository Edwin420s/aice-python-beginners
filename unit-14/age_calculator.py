# Unit 14 - Task 2: Age Calculator With Type Conversion
# Convert user age input directly to an integer and perform age calculations.

current_year = 2026
age = int(input("Enter your age: "))

estimated_birth_year = current_year - age
age_in_ten_years = age + 10
years_until_100 = 100 - age
year_turning_100 = current_year + years_until_100

print(f"\nYou are {age} years old.")
print(f"Your estimated birth year is {estimated_birth_year}.")
print(f"In 10 years, you will be {age_in_ten_years} years old.")
print(f"Years until you turn 100: {years_until_100} (around {year_turning_100}).")
