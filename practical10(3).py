from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


serv_obj=Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serv_obj)

driver.get("https://jqueryui.com/datepicker/")
driver.maximize_window()

driver.switch_to.frame(0)
# driver.find_element(By.XPATH,"//*[@id='datepicker']").send_keys("06/09/2004")

driver.find_element(By.XPATH,"//*[@id='datepicker']").click()


while True:

    month = driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div/div/span[1]").text
    year = driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div/div/span[2]").text


    if month=="December" and year=="2025":
         break
    else:
         driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div/a[2]/span").click()



driver.find_element(By.CSS_SELECTOR,"a[data-date='30']").click()