# video code
'''
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

from selenium.webdriver.common.by import By

serv_obj = Service("D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)
driver.implicitly_wait(10)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()
time.sleep(2)

regilink=Keys.CONTROL+Keys.RETURN
driver.find_element(By.LINK_TEXT,"Register").send_keys(regilink)
'''

# chatgpt code
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# serv_obj = Service("D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()
driver.implicitly_wait(10)

# driver.get("https://demo.nopcommerce.com/")
# driver.get("https://demo.automationtesting.in/Register.html")
# driver.get("https://parabank.parasoft.com/parabank/register.htm")

# driver.maximize_window()
# time.sleep(2)

# CTRL + ENTER to open link in new tab
# driver.find_element(By.LINK_TEXT, "Register").send_keys(Keys.CONTROL + Keys.ENTER)

#opens a new tab and switches to new tab
driver.get("https://www.opencart.com/")
driver.switch_to.new_window('tab')
driver.get("https://www.orangehrm.com/")

#opens a new browser windows and switches to new window
# driver.get("https://www.opencart.com/")
# driver.switch_to.new_window('window')
# driver.get("https://www.orangehrm.com/")

time.sleep(3)

input("Press Enter to close browser...")
driver.quit()
