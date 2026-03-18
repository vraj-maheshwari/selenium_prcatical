from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

# Launch browser
driver = webdriver.Chrome()
driver.get("https://jqueryui.com/draggable/")

# The draggable box is inside an iframe → switch into it
driver.switch_to.frame(0)

# Locate the draggable element
box = driver.find_element(By.ID, "draggable")

# Create ActionChains object
actions = ActionChains(driver)

# Drag the box by 150px right and 100px down
actions.drag_and_drop_by_offset(box, 150, 100).perform()

# Pause to see the result
time.sleep(2)

# Close browser
driver.quit()
