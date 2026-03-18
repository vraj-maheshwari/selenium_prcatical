# from selenium import webdriver

# def headless_chrome():
#     from selenium.webdriver.chrome.service import Service
#     serv_obj = Service("D:\\Y.R.G SIR\\Driver\\chromedriver.exe")
#     ops=webdriver.ChromeOptions()
#     ops.headless=True
#     driver = webdriver.Chrome(service=serv_obj)
#     return driver

# def headless_edge():
#     from selenium.webdriver.edge.service import Service
#     serv_obj = Service("D:\\Y.R.G SIR\\Driver\\msedgedriver.exe")
#     ops=webdriver.EdgeOptions()
#     ops.headless=True
#     driver = webdriver.Edge(service=serv_obj)
#     return driver

# def headless_firefox():
#     from selenium.webdriver.firefox.service import Service
#     serv_obj = Service("D:\\Y.R.G SIR\\Driver\\geckodriver.exe")
#     ops=webdriver.FirefoxOptions()
#     ops.headless=True
#     driver = webdriver.Firefox(service=serv_obj)
#     return driver

# # driver = headless_chrome()
# # driver = headless_edge()
# driver = headless_firefox()
# driver.get("https://demo.nopcommerce.com/")
# print(driver.title)
# print(driver.current_url)
# driver.close()


from selenium import webdriver

def headless_chrome():
    options = webdriver.ChromeOptions()
    options.headless = True
    options.add_argument("--window-size=1920,1080")  # ensures proper rendering
    driver = webdriver.Chrome(options=options)       # Selenium auto-manages ChromeDriver
    return driver

def headless_edge():
    options = webdriver.EdgeOptions()
    options.headless = True
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Edge(options=options)         # Selenium auto-manages EdgeDriver
    return driver

def headless_firefox():
    options = webdriver.FirefoxOptions()
    options.headless = True
    options.add_argument("--width=1920")
    options.add_argument("--height=1080")
    driver = webdriver.Firefox(options=options)      # Selenium auto-manages GeckoDriver
    return driver

# Example usage
driver = headless_chrome()       # or headless_edge(), headless_firefox()
driver.get("https://demo.nopcommerce.com/")
print(driver.title)
print(driver.current_url)
driver.quit()

driver = headless_edge()       # or headless_edge(), headless_firefox()
driver.get("https://demo.nopcommerce.com/")
print(driver.title)
print(driver.current_url)
driver.quit()
