from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.by import By
import time
import mysql.connector

# serv_obj = Service("D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
# driver = webdriver.Chrome(service=serv_obj)
driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposit-calculator-SBI-BSB001.html")
driver.maximize_window()

try:
    con = mysql.connector.connect(host="localhost", port=3306, user="root", passwd="root", database="mydb")
    curs = con.cursor()  # create cursor
    curs.execute("select * from caldata")

    for row in curs:
        # Reading data from Excel
        pric = row[0]
        rateofinterest = row[1]
        per1 = row[2]
        per2 = row[3]
        freq = row[4]
        exp_mvalue = row[5]

        # CLEAR OLD INPUTS (Fix #1)
        driver.find_element(By.ID, "principal").clear()
        driver.find_element(By.ID, "interest").clear()
        driver.find_element(By.ID, "tenure").clear()

        # Passing data to the application
        driver.find_element(By.ID, "principal").send_keys(pric)
        driver.find_element(By.ID, "interest").send_keys(rateofinterest)
        driver.find_element(By.ID, "tenure").send_keys(per1)

        perioddrp = Select(driver.find_element(By.ID, "tenurePeriod"))
        perioddrp.select_by_visible_text(per2)

        # CORRECT DROPDOWN FOR FREQUENCY (Fix #2)
        frequencydrp = Select(driver.find_element(By.ID, "frequency"))
        frequencydrp.select_by_visible_text(freq)

        # CLICK CALCULATE BUTTON USING JS (Fix #3)
        calc_btn = driver.find_element(By.XPATH, "//*[@id='fdMatVal']/div[2]/a[1]/img")
        driver.execute_script("arguments[0].click();", calc_btn)

        time.sleep(1)

        act_mvalue = driver.find_element(By.XPATH, "//span[@id='resp_matval']/strong").text

        # Validation
        if float(exp_mvalue) == float(act_mvalue):
            print("test passed")
        else:
            print("test failed")

        # CORRECT RESET BUTTON (Fix #4)
        reset_btn = driver.find_element(By.XPATH, "//*[@id='fdMatVal']/div[2]/a[2]/img")
        driver.execute_script("arguments[0].click();", reset_btn)

        time.sleep(2)
    con.close()

except:
    print("Connection is fail or unsuccessful...")

driver.close()