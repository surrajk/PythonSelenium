import openpyxl
book = openpyxl.load_workbook('/Users/surrajkhopkar/Library/CloudStorage/GoogleDrive-surraj.khopkar@gmail.com/My Drive/CodeBase/PythonSelenium/TestData/PythonDemo.xlsx')
sheet = book.active
cell = sheet.cell(row=1,column=2)
print(cell.value)
sheet.cell(row=2,column=2).value = "Joe"
book.save('/Users/surrajkhopkar/Library/CloudStorage/GoogleDrive-surraj.khopkar@gmail.com/My Drive/CodeBase/PythonSelenium/TestData/PythonDemo.xlsx')

# print all the rows containing values
actual_rows = 0
for row in sheet.iter_rows(values_only=True):
    if any(cell is not None for cell in row):
        actual_rows += 1
print(actual_rows)

# print all the columns containing values
actual_columns = 0
for column in sheet.iter_cols(values_only=True):
    if any(cell is not None for cell in column):
        actual_columns += 1
print(actual_columns)

for i in range(1, actual_rows+1):
    if sheet.cell(row=i,column=1).value == 'TestCase2':
        for j in range(1,actual_columns+1):
            print(sheet.cell(row=i,column=j).value)