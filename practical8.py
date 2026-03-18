from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


serviceobj = Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serviceobj)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

#1)seelct specific checkbox
driver.find_element(By.XPATH,"(//label[normalize-space()='Sunday'])[1]").click()

#2)select all checkbox
# //input[@type='checkbox' and @class='form-check-input']
# checckboxes = driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@id,'day')]")

#way 1
# for i in range(len(checckboxes)):
#     checckboxes[i].click()

#way2
# for i in checckboxes:
#     i.click()

#3)select chooseing
# for i in checckboxes:
#     if i.get_attribute('id') == 'sunday' or i.get_attribute('id') == 'tuesday':
#         i.click()


driver.quit()