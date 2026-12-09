from selenium import webdriver
from selenium.webdriver.common.by import By
chrome_options=webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=chrome_options)

driver.get("https://www.python.org/")
search=driver.find_element(By.NAME,value="q")
button=driver.find_element(By.ID,value="submit")
print(button.size)

driver.quit()