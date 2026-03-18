from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.select import Select
import XLUtils
from selenium.webdriver.common.by import By
import time

# serv_obj = Service("D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposit-calculator-SBI-BSB001.html")
driver.maximize_window()

# Close popup if present
try:
    driver.find_element(By.XPATH, "//button[contains(@class,'close')]").click()
except:
    pass

file = "C:\\Users\\vrajm\\Downloads\\caldata.xlsx"
rows = XLUtils.getRowCount(file,"Sheet1")

for r in range(2,rows+1):

    # Reading data from Excel
    pric = XLUtils.readData(file,"Sheet1",r,1)
    rateofinterest = XLUtils.readData(file,"Sheet1",r,2)
    per1 = XLUtils.readData(file,"Sheet1",r,3)
    per2 = XLUtils.readData(file,"Sheet1",r,4)
    freq = XLUtils.readData(file,"Sheet1",r,5)
    exp_mvalue = XLUtils.readData(file,"Sheet1",r,6)

    # CLEAR OLD INPUTS (Fix #1)
    driver.find_element(By.ID,"principal").clear()
    driver.find_element(By.ID,"interest").clear()
    driver.find_element(By.ID,"tenure").clear()

    # Passing data to the application
    driver.find_element(By.ID,"principal").send_keys(pric)
    driver.find_element(By.ID,"interest").send_keys(rateofinterest)
    driver.find_element(By.ID,"tenure").send_keys(per1)

    perioddrp = Select(driver.find_element(By.ID,"tenurePeriod"))
    perioddrp.select_by_visible_text(per2)

    # CORRECT DROPDOWN FOR FREQUENCY (Fix #2)
    frequencydrp = Select(driver.find_element(By.ID,"frequency"))
    frequencydrp.select_by_visible_text(freq)

    # CLICK CALCULATE BUTTON USING JS (Fix #3)
    calc_btn = driver.find_element(By.XPATH, "//*[@id='fdMatVal']/div[2]/a[1]/img")
    driver.execute_script("arguments[0].click();", calc_btn)

    time.sleep(1)

    act_mvalue = driver.find_element(By.XPATH,"//span[@id='resp_matval']/strong").text

    # Validation
    if float(exp_mvalue) == float(act_mvalue):
        print("test passed")
        XLUtils.writeData(file,"Sheet1",r,8,"Passed")
        XLUtils.fillGreenColor(file,"Sheet1",r,8)
    else:
        print("test failed")
        XLUtils.writeData(file, "Sheet1", r, 8, "Failed")
        XLUtils.fillRedColor(file, "Sheet1", r, 8)

    # CORRECT RESET BUTTON (Fix #4)
    reset_btn = driver.find_element(By.XPATH, "//*[@id='fdMatVal']/div[2]/a[2]/img")
    driver.execute_script("arguments[0].click();", reset_btn)

    time.sleep(1)

driver.quit()