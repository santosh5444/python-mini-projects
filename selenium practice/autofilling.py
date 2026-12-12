from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
chrome_options=webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=chrome_options)
driver.get("https://en.wikipedia.org/wiki/Main_Page")

# article=driver.find_element(By.CSS_SELECTOR,"#mwDw")
# article.click()

driver.find_element(By.CSS_SELECTOR, "#p-search .search-toggle").click()

search_box = driver.find_element(By.NAME, "search")
search_box.send_keys("PYTHON",Keys.ENTER)


