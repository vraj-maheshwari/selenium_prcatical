from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time


serv_obj=Service("chromedriver-win64/chromedriver.exe")
driver=webdriver.Chrome(service=serv_obj)

driver.get("https://doubleclicktest.com/")
driver.maximize_window()


btn = driver.find_element(By.XPATH,'//*[@id="click"]')

act = ActionChains(driver)

act.double_click(btn).perform()
time.sleep(1)
act.double_click(btn).perform()
time.sleep(1)