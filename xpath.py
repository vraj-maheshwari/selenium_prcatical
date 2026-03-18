from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


serviceobj = Service("C:/drivers/chromedriver-win64/chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serviceobj)
driver.get("https://www.flipkart.com/")

driver.maximize_window()

# driver.find_element(By.XPATH,'/html/body/div[1]/div/div[1]/div/div/div/div/div/div/div/div/div/div[1]/div/div/header/div[1]/div[2]/form/div/div/input').send_keys("tv")
# driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[2]/form[1]/div[1]/button[1]/*[name()='svg'][1]").click()


#"or" ane "and" no use 
driver.find_element(By.XPATH,"//input[@name='q' or @class='Pke_EE']").send_keys("tv")
#input ni jagayye * muki sakay tag name na khabar hoy to


driver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]/header[1]/div[1]/div[2]/form[1]/div[1]/button[1]/*[name()='svg'][1]").click()
                    
#if id are 2 stop and start so we can use contaits "st"
driver.find_element(By.XPATH,"//input[contains(@id,'st')]").send_keys("xyz")
driver.find_element(By.XPATH,"//input[starts-with(@id,'st')]").send_keys("xyz")