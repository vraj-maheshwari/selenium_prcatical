from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import requests

serviceobj = Service("C:/drivers/chromedriver-win64/chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serviceobj)

driver.get("http://www.deadlinkcity.com/")
driver.maximize_window()

L = driver.find_elements(By.TAG_NAME,'a')
print(len(L))

broken=0

for i in L:
    url = i.get_attribute('href')
    
    try:
        response = requests.head(url)
    except:
        None

    if response.status_code >= 400:
         broken=broken+1
         print(url)

print("total broken links: ",broken)