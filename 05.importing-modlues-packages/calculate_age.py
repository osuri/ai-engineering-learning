from datetime import date

def calculate_age(birth_year):
    current_year = date.today().year
    return current_year - birth_year

print("Age :" , calculate_age(2020))
    