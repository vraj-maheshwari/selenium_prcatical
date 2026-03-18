# from selenium import webdriver
# import time

# # Launch browser
# driver = webdriver.Chrome()
# driver.get("https://www.countries-ofthe-world.com/flags-of-the-world.html")   # Replace with your website

# # Wait for page to load
# time.sleep(2)

# # Scroll down 3000 pixels from the top
# driver.execute_script("window.scrollTo(0, 3000);")

# # Optional: wait to observe the scroll
# time.sleep(3)

# driver.quit()















# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# # Launch browser
# driver = webdriver.Chrome()
# driver.get("https://www.countries-ofthe-world.com/flags-of-the-world.html")

# # Wait for page to load
# time.sleep(2)

# # Find the target element (the 86th country flag image)
# element = driver.find_element(By.XPATH, '//*[@id="ct-list"]/table[1]/tbody/tr[86]/td[1]/img')

# # Scroll until that element is visible
# driver.execute_script("arguments[0].scrollIntoView(true);", element)

# # Optional: wait so you can see it scroll and highlight
# time.sleep(3)

# driver.quit()







from selenium import webdriver
import time

# Launch browser
driver = webdriver.Chrome()
driver.get("https://www.countries-ofthe-world.com/flags-of-the-world.html")

# Wait for page to load
time.sleep(2)

# Scroll to the bottom of the page
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

# Optional: wait to observe the scroll
time.sleep(3)

driver.quit()
