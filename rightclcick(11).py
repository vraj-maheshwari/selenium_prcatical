from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# serv_obj = Service(r"D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("http://swisnl.github.io/jQuery-contextMenu/demo.html")
driver.maximize_window()

button=driver.find_element(By.XPATH,"//span[@class='context-menu-one btn btn-neutral']")

act=ActionChains(driver)
act.context_click(button).perform() # right click

time.sleep(5)
driver.find_element(By.XPATH,"//span[normalize-space()='Copy']").click() #copy
driver.switch_to.alert.accept()
time.sleep(5)

input("Press Enter to close browser...")
driver.quit()