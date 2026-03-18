#video code
'''
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

serv_obj = Service(r"D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()

time.sleep(5)

# LOGIN
driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(3)

# Admin → User Management → Users
admin=driver.find_element(By.XPATH, "//span[text()='Admin']")
time.sleep(3)

#mouseHover
act=ActionChains(driver)
act.move_to_element(admin).click().perform()
'''


from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait        # ✅ Added
from selenium.webdriver.support import expected_conditions as EC # ✅ Added
import time

# serv_obj = Service(r"D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
time.sleep(3)

# ✅ Wait for login elements to appear (important)
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.NAME, "username")))

# LOGIN
driver.find_element(By.NAME, "username").send_keys("Admin")
driver.find_element(By.NAME, "password").send_keys("admin123")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(3)

# ✅ Wait for Admin tab to load
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//span[text()='Admin']")))

# Admin → User Management → Users
admin = driver.find_element(By.XPATH, "//span[text()='Admin']")
time.sleep(3)

# mouseHover + Click
act = ActionChains(driver)
act.move_to_element(admin).click().perform()
time.sleep(5)

# ✅ Wait for System Users page (confirmation page)
WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//h5[text()='System Users']")))
print("✅ Successfully navigated to Admin → User Management → Users page")

# ✅ Keep window open until user closes
input("Press Enter to close browser...")
driver.quit()