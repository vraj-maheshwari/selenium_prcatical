from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


serviceobj = Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serviceobj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

L = driver.find_elements(By.TAG_NAME,'a')
print(len(L))

for i in L:
    print(i.get_attribute('href'))