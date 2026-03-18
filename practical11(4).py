from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time


serv_obj=Service("chromedriver-win64/chromedriver.exe")
driver=webdriver.Chrome(service=serv_obj)

driver.get("https://demo.automationtesting.in/Static.html")
driver.maximize_window()


pic = driver.find_element(By.XPATH,'//*[@id="angular"]')
dropplac = driver.find_element(By.XPATH,'//*[@id="droparea"]')

act = ActionChains(driver)

act.drag_and_drop(pic,dropplac).perform()

time.sleep(2)