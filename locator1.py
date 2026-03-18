from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


serviceobj = Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serviceobj)

driver.get("https://demo.nopcommerce.com/")

driver.maximize_window()

#id locator and class locator
# driver.find_element(By.ID, "small-searchterms").send_keys("Asus Laptop")
# driver.find_element(By.CLASS_NAME,"search-box-button").click()

#name locator
# driver.find_element(By.NAME, "q").send_keys("Asus Laptop")

#link text
# driver.find_element(By.LINK_TEXT,"Register").click()

#partial link text
# driver.find_element(By.PARTIAL_LINK_TEXT,"Reg").click()


# #class
# sliders = driver.find_elements(By.CLASS_NAME,"slider-img")
# print("number of slider image is: ",len(sliders))

#links find
# links = driver.find_elements(By.TAG_NAME,"a")
# print("number of links is: ",len(links))

# driver.close()
# driver.quit()