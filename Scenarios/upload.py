import time

import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

def update_excel_data(filePath, searchTerm, colName, new_value):
    # Edit the Excel with updated value
    workbook = openpyxl.load_workbook(filePath)
    sheet = workbook.active
    Dict = {}
    actual_rows = 0
    for row in sheet.iter_rows(values_only=True):
        if any(cell is not None for cell in row):
            actual_rows += 1

    actual_columns = 0
    for column in sheet.iter_cols(values_only=True):
        if any(cell is not None for cell in column):
            actual_columns += 1

    for i in range(1,actual_columns+1):
        if sheet.cell(row=1, column=i).value == colName:
            Dict['col'] = i
            print(i)

    for i in range(1,actual_rows+1):
        for j in range(1,actual_columns+1):
            if sheet.cell(row=i,column=j).value == searchTerm:
                Dict['row'] = i
                print(i)

    sheet.cell(row=Dict['row'], column=Dict['col']).value = new_value
    workbook.save(filename='/Users/surrajkhopkar/Downloads/download.xlsx')

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/upload-download-test/")
time.sleep(5)
fruit_name = 'Apple'
wait = WebDriverWait(driver=driver, timeout=5)
#wait.until(expected_conditions.presence_of_element_located((By.ID,"downloadButton")))
time.sleep(5)
driver.find_element(By.ID,"downloadButton").click()
time.sleep(5)
update_excel_data(filePath='/Users/surrajkhopkar/Downloads/download.xlsx', searchTerm='Apple', colName='price', new_value=500)






driver.find_element(By.CSS_SELECTOR,"input[type='file']").send_keys("/Users/surrajkhopkar/Downloads/download.xlsx")
toast_locator = (By.CSS_SELECTOR, ".Toastify__toast-body div:nth-child(2)")
wait.until(expected_conditions.visibility_of_element_located(toast_locator))
print(driver.find_element(*toast_locator).text)
time.sleep(5)
priceColumn = driver.find_element(By.XPATH,"//div[text()='Price']").get_attribute("data-column-id")
actual_price = driver.find_element(By.XPATH,"//div[text()='"+fruit_name+"']/parent::div/parent::div/div[@id='"+priceColumn+"']").text
print(actual_price)
