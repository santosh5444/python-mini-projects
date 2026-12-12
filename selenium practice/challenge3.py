from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_options=webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)


driver=webdriver.Chrome(chrome_options)
driver.get("https://appbrewery.github.io/fake-newsletter-signup/")

first_name=driver.find_element(By.NAME,"fName")
last_name=driver.find_element(By.NAME,"lName")
mail=driver.find_element(By.NAME,"email")

first_name.send_keys("ram")
last_name.send_keys("santosh")
mail.send_keys("rs@gmail.com")

submit=driver.find_element(By.CSS_SELECTOR,value="form button")
submit.click()

