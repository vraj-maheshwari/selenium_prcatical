from selenium import webdriver
from selenium.webdriver.chrome.service import Service



serviceobj = Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serviceobj)


driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

print("title is",driver.title)

print("currrent url",driver.current_url)

print("page source is ",driver.page_source)

driver.close()