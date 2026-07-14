from faker import Faker
from openpyxl import Workbook

fake = Faker()

wb = Workbook()
ws = wb.active

print("Program started")
print(fake.name())
print("Program finished")