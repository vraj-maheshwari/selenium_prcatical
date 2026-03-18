from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# serv_obj = Service(r"D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("https://www.jqueryscript.net/demo/Price-Range-Slider-jQuery-UI/")
driver.maximize_window()

min_slider=driver.find_element(By.XPATH,"//body//div//span[1]")
max_slider=driver.find_element(By.XPATH,"//body//div//span[2]")

print("Location of sliders Before Moving...")
print(min_slider.location) # {'x': 627, 'y': 29}
print(max_slider.location) # {'x': 649, 'y': 30}

act=ActionChains(driver)
act.drag_and_drop_by_offset(min_slider,13,0).perform()
act.drag_and_drop_by_offset(max_slider,-49,0).perform()

print("Location of sliders After Moving...")
print(min_slider.location) # {'x': 607, 'y': 54}
print(max_slider.location) # {'x': 629, 'y': 55}

input("Press Enter to close browser...")
driver.quit()