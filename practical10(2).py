from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj=Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

# print(len(driver.find_elements(By.XPATH,"//table[@name='BookTable'][1]/tbody/tr")))

# print(len(driver.find_elements(By.XPATH,"//table[@name='BookTable'][1]/tbody/tr[1]/th")))



rows = len(driver.find_elements(By.XPATH, "//table[@name='BookTable']/tbody/tr"))
cols = len(driver.find_elements(By.XPATH, "//table[@name='BookTable']/tbody/tr[1]/th"))

print("Total rows:", rows)
print("Total columns:", cols)
print("\nTable Data (without header):")

# Loop through table rows starting from row 2 to skip header
for r in range(2, rows + 1):
    for c in range(1, cols + 1):
        # Read each cell’s text
        cell_value = driver.find_element(
            By.XPATH, f"//table[@name='BookTable']/tbody/tr[{r}]/td[{c}]"
        ).text
        print(cell_value, end="  ")
    print()