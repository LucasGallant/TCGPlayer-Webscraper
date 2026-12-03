import requests
from selenium import webdriver 
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Firefox()
driver.get("https://www.tcgplayer.com/product/731712/yugioh-magnificent-maestros-gordian-slicer?page=1&Language=English")


img = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.CSS_SELECTOR, ".v-lazy-image")))
url = img.get_attribute("src")

resp = requests.get(url, timeout=15)
resp.raise_for_status()
with open("card.jpg", "wb") as f:
    f.write(resp.content)
driver.quit()