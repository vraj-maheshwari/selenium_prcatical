import openpyxl

#File-->Workbook-->Sheets-->Rows-->Cells

file = "C:\\Users\\vrajm\\Downloads\\data.xlsx"
workbook = openpyxl.load_workbook(file)
sheet = workbook["Sheet1"]

rows = sheet.max_row # count number of rows in an Excel sheet 6
cols = sheet.max_column # count number of column in an Excel sheet 4

#Reading all the rows & columns from Excel sheet
for r in range(1,rows+1):
    for c in range(1,cols+1):
        print(sheet.cell(r,c).value,end='     ')
    print()