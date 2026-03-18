from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


# serv_obj = Service(r"D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("https://text-compare.com/")
driver.maximize_window()

input1 = driver.find_element(By.XPATH,"//textarea[@id='inputText1']")
input2 = driver.find_element(By.XPATH,"//textarea[@id='inputText2']")

input1.send_keys("Welcome to selenium")

act=ActionChains(driver)

#input1  ---> Ctrl+A Select the text
act.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()

#input1  ---> Ctrl+C Copy the text
act.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()

#Press Tab key to navigate to input2(second)
act.send_keys(Keys.TAB).perform()

#input2 ---> Ctrl+v past the text
act.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()

input("Press Enter to close browser...")
driver.quit()