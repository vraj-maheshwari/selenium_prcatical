from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# service = Service("D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=service)
driver = webdriver.Chrome()

driver.get("https://www.file.io/")
driver.maximize_window()

time.sleep(5)

driver.find_element(By.XPATH, "//input[@type='file']").send_keys(r"C:\Users\vrajm\Downloads\ambassodor.pdf")
time.sleep(5)

print("File uploaded successfully to file.io")

time.sleep(5)
driver.quit()