import openpyxl

# Same data
# file = "D:\\Y.R.G SIR\\testdata.xlsx"
# workbook = openpyxl.load_workbook(file)
# sheet = workbook.active  # (or) sheet = workbook["Sheet1"] ---> get active sheet from Excel
#
# for r in range(1,6):
#     for c in range(1,4):
#         sheet.cell(r,c).value = "Welcome"
#
# workbook.save(file)


# Multiple data
file = r"C:\\Users\\vrajm\\Downloads\\testdata1.xlsx"
workbook = openpyxl.load_workbook(file)
sheet = workbook.active  # (or) sheet = workbook["Sheet1"] ---> get active sheet from Excel

sheet.cell(1,1).value = 123
sheet.cell(1,2).value = "Smith"
sheet.cell(1,3).value = "engineer"

sheet.cell(2,1).value = 456
sheet.cell(2,2).value = "john"
sheet.cell(2,3).value = "manager"

sheet.cell(3,1).value = 789
sheet.cell(3,2).value = "dev"
sheet.cell(3,3).value = "developer"

workbook.save(file) # save the file after entering the data