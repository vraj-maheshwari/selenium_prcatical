from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


serviceobj = Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serviceobj)
driver.get("https://www.flipkart.com/")

searchbox = driver.find_element(By.XPATH,"//input[@class='Pke_EE']")

print(searchbox.is_displayed())

print(searchbox.is_enabled())

#is_selected 

driver.close()
#drive.quite()

#driver.forward()
#driver.back()
#driver.refresh()