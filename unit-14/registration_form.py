# Unit 14 - Task 4: Mini Registration Form
# Collect student registration details, clean text fields with method chaining,
# convert numeric inputs, and display a formatted registration summary.

print("=" * 48)
print("       AiCE STUDENT REGISTRATION FORM")
print("=" * 48)

full_name = input("Enter your full name: ").strip().title()
country = input("Enter your country: ").strip().title()
email = input("Enter your email address: ").strip().lower()
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA (0.0 - 4.0): "))

current_year = 2026
estimated_birth_year = current_year - age
gpa_percentage = (gpa / 4.0) * 100
country_code = country[:3].upper()
student_id = f"AICE-{country_code}-{estimated_birth_year}"

print("\n" + "=" * 48)
print("            REGISTRATION SUMMARY")
print("=" * 48)
print(f"Student ID:           {student_id}")
print(f"Full Name:            {full_name}")
print(f"Country:              {country}")
print(f"Email:                {email}")
print(f"Age:                  {age} years old")
print(f"Estimated Birth Year: {estimated_birth_year}")
print(f"GPA:                  {gpa:.2f} / 4.00 ({gpa_percentage:.1f}%)")
print("=" * 48)
print(f"Welcome to AiCE, {full_name}! Your registration is complete.")
