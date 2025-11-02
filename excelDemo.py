import openpyxl
book = openpyxl.load_workbook(filename="//Users//surajkhopkar//Library//CloudStorage//GoogleDrive-surraj@surrajkhopkar.com//My Drive//Career//CodeBase//PythonSelenium//TestData//PythonDemo.xlsx")
sheet = book.active
cell = sheet.cell(row=1,column=2)
print(cell.value)
