import cardDatabase
from selenium import webdriver 
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

RED = '\033[91m'
YELLOW = '\033[93m'
RESET = '\033[0m'

nameXPATH = "/html/body/div[3]/div/div/section[2]/section/div[2]/div[2]/div[1]/h1"
priceXPATH = "/html/body/div[3]/div/div/section[2]/section/div[2]/div[2]/section[3]/div/div[1]/div[2]/section/div/table/tr[1]/td[2]"
avgDailySoldXPATH = "/html/body/div[3]/div/div/section[2]/section/div[2]/div[2]/section[3]/div/div[1]/div[3]/section/table/tr[2]/td[4]"
setNameXPATH = "/html/body/div[3]/div/div/section[2]/section/div[2]/div[2]/div[1]/div/div/div/a/span"

#so it doesnt open a visable window
options = webdriver.FirefoxOptions()
options.add_argument("--headless")
def parsePrice(text):
    text = text.replace("$", "").replace(",", "").strip()
    try:
        return float(text)
    except ValueError:
        return None
    
def scrapeCardUrl(url, driver):

    driver.get(url)

    try:
        # have to use WebDriverWait or else it will return null
        name = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, nameXPATH)))
        price = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, priceXPATH)))
        avgDailySold = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, avgDailySoldXPATH)))
        setName = WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, setNameXPATH)))

    # exception if no element was found for any of them
    # NEEDS TO BE CHANGED TO CHECK INDIVIDUAL
    except TimeoutException:
        print(f"{RED}Didnt find for: {url}{RESET}")
    else:
        if price:
            price = price.text
            price = parsePrice(price)
            if price is None:   
                print(f"{YELLOW}No price for {url}, skipping{RESET}")
                return
        cardDatabase.databaseInsert(url, name.text, price, avgDailySold.text, setName.text)

def startScrape(urls):
    driver = webdriver.Firefox(options=options)
    for url in urls:
        scrapeCardUrl(url, driver)
        print("Finished for URL: " + url)
    driver.quit()