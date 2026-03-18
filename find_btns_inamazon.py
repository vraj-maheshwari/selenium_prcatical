from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


serviceobj = Service("chromedriver-win64/chromedriver.exe")


driver = webdriver.Chrome(service=serviceobj)
driver.maximize_window()


driver.get("https://www.flipkart.com/")
WebDriverWait(driver, 10).until(EC.presence_of_all_elements_located((By.TAG_NAME, "button")))


btns = driver.find_elements(By.TAG_NAME, "button")
inputs = driver.find_elements(By.XPATH, "//input[@type='button']")


print("Total number of buttons:", len(btns)+len(inputs))


count = 1
for btn in btns:
    print(str(count) + " " + btn.text.strip())
    count += 1


for inp in inputs:
    print(str(count)+ " " + inp.text.strip())
    count += 1

driver.quit()
