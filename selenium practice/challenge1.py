from selenium import webdriver
from selenium.webdriver.common.by import By
from yt_dlp.utils import find_element

chrome_options=webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver=webdriver.Chrome(options=chrome_options)
driver.get("https://www.python.org/")
times=driver.find_elements(By.CSS_SELECTOR,value=".event-widget time")
events=driver.find_elements(By.CSS_SELECTOR,value=".event-widget li a")
final={}

for n in range(len(times)):
    final[n]={
        "time":times[n].text,
        "name":events[n].text
    }

driver.quit()