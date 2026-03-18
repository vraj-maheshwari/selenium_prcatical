from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import os

# serv_obj = Service("D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

# driver.save_screenshot("D:\\Y.R.G SIR\\All_Practical\\Assignment-13\\homepage.png")
driver.save_screenshot(os.getcwd()+"\\homepage.png")
# driver.get_screenshot_as_file(os.getcwd()+"\\homepage.png")

# saves in binary format
# driver.get_screenshot_as_png()
# driver.get_screenshot_as_base64()

driver.quit()