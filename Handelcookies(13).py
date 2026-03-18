from selenium import webdriver
from selenium.webdriver.chrome.service import Service


driver = webdriver.Chrome()
driver.implicitly_wait(10)

driver.get("https://nopcommerce.com/")
driver.maximize_window()

#Capture cookies from the browser
cookies = driver.get_cookies()
print("size of cookies:",len(cookies)) #2

# print details of all cookies
# for c in cookies:
#     # print(c)
#     print(c.get('name'),":",c.get('value'))

# Add new cookie to the browser
driver.add_cookie({"name":"MyCookie", "value":"123456"})
cookies = driver.get_cookies()
print("size of cookies after adding new one:",len(cookies)) #3

#delete specific cookie from the browser
driver.delete_cookie("MyCookie")
cookies = driver.get_cookies()
print("size of cookies after deleted one",len(cookies)) #2

#delete all the cookies
driver.delete_all_cookies()
cookies=driver.get_cookies()
print("size of cookies after deleted all",len(cookies)) #0

input("Press Enter to close browser...")
driver.quit()