from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Use Service object (modern method)
service = Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get('https://money.rediff.com/gainers')

textt = driver.find_element(By.XPATH,"//a[contains(text(),'Mish Designs')]/self::a").text
print(textt)

#parent
textt = driver.find_element(By.XPATH,"//a[contains(text(),'Mish Designs')]/parent::td").text
print(textt)

#ancestor (dada)
textt = driver.find_element(By.XPATH,"//a[contains(text(),'Mish Designs')]/ancestor::tr").text
print(textt)

#ancestor (dada)
textt = driver.find_elements(By.XPATH,"//a[contains(text(),'Mish Designs')]/ancestor::tr/child::td")
print(len(textt))

#decentor
textt = driver.find_element(By.XPATH,"//a[contains(text(),'Mish Designs')]/ancestor::tr/descendant::*").text
print(textt)

textt = driver.find_elements(By.XPATH,"//a[contains(text(),'Mish Designs')]/ancestor::tr/descendant::*")
print(len(textt))

textt = driver.find_element(By.XPATH,"//a[contains(text(),'Mish Designs')]/ancestor::tr/following::*").text
print(textt)

textt = driver.find_element(By.XPATH,"//a[contains(text(),'Mish Designs')]/ancestor::tr/preceding::*").text
print(textt)

textt = driver.find_element(By.XPATH,"//a[contains(text(),'Mish Designs')]/ancestor::tr/following-sibling::*").text
print(textt)


textt = driver.find_elements(By.XPATH,"//a[contains(text(),'Mish Designs')]/ancestor::tr/following-sibling::*")
print(len(textt))
