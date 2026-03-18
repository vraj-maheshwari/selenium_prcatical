from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


serviceobj = Service("chromedriver-win64/chromedriver.exe")
driver = webdriver.Chrome(service=serviceobj)

driver.get("https://www.facebook.com/")

driver.maximize_window()

#tage and id   ->using # symbol -> tagname#idname --------------------------------------------------------
#option1
# driver.find_element(By.CSS_SELECTOR,"input#email").send_keys("xyz")
#option 2
# driver.find_element(By.CSS_SELECTOR,"#email").send_keys("xyz")




#tag and class -> uing . symbol ->  tagname.classname -----------------------------------------------------------
# class name is  = inputtext _55r1 _6luy -> it gives errro coz inputext space so just consider before space part
# driver.find_element(By.CSS_SELECTOR,"input.inputtext _55r1 _6luy").send_keys("xyz")  
# driver.find_element(By.CSS_SELECTOR,"input.inputtext").send_keys("xyz")  

#option1
# driver.find_element(By.CSS_SELECTOR,"input.inputtext").send_keys("xyz") 

#option2
# driver.find_element(By.CSS_SELECTOR,".inputtext").send_keys("xyz")
#note -> actually it find 2 elemets but working with first one


#tag and attribute  --> tagname[attribute=value]
# driver.find_element(By.CSS_SELECTOR,"input[data-testid='royal-email']").send_keys("xyz")


#tag,class and attribute  --> tganme.classname[attribute=value]
# driver.find_element(By.CSS_SELECTOR,"input.inputtext[data-testid='royal-pass']").send_keys("xyz")

