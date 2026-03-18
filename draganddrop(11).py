from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# serv_obj = Service(r"D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()
driver.implicitly_wait(10)

# driver.get("https://web.archive.org/web/20220324070656/http://www.dhtmlgoodies.com/scripts/drag-drop-custom/demo-drag-drop-3.html")
driver.get("https://jqueryui.com/droppable/")
driver.maximize_window()

frame = driver.find_element(By.CLASS_NAME, "demo-frame")
driver.switch_to.frame(frame)

source_ele=driver.find_element(By.ID,"draggable")
target_ele=driver.find_element(By.ID,"droppable")

act=ActionChains(driver)
# act.drag_and_drop(source_ele,target_ele).perform() # drag and drop operation
act.click_and_hold(source_ele).pause(1).move_to_element(target_ele).pause(1).release().perform()
print("✅ Drag and drop executed successfully!")
time.sleep(2)

input("Press Enter to close browser...")
driver.quit()

 