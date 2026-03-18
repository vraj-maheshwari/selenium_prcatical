from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time


serv_obj=Service("chromedriver-win64/chromedriver.exe")
driver=webdriver.Chrome(service=serv_obj)

driver.get("https://cps-check.com/right-button-click-test")
driver.maximize_window()

btn = driver.find_element(By.XPATH,'//*[@id="clicker"]')


act = ActionChains(driver)

act.context_click(btn).perform()
time.sleep(1)
act.context_click(btn).perform()
time.sleep(1)
act.context_click(btn).perform()
time.sleep(10)