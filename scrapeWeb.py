from selenium.common.exceptions import TimeoutException
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#CSS worked better than XPATH for some reason
cardUrlCSS = "html body div#app.app-container div div.marketplace section.marketplace__content section.unified-search section section.search-layout-hfb section section.search-results div.search-result div.search-result__content div.search-result__product div.product-card div.product-card__content a"
sortButtonXPATH = "/html/body/div[3]/div/div/section[2]/section/section/div[2]/div[2]/div[1]/div/div/div[2]/div/div/div/div/div[1]"
bestSellingXPATH = "/html/body/div[3]/div/div/section[2]/section/section/div[2]/div[2]/div[1]/div/div/div[2]/div/div/div/div/div[2]/ul/li[2]/span"
nextButtonCSS = "html body div#app.app-container div div.marketplace section.marketplace__content section.unified-search section section.search-layout-hfb section div.tcg-pagination.search-pagination a.is-active.router-link-exact-active.tcg-button.tcg-button--md.tcg-standard-button.tcg-standard-button--flat"

options = webdriver.FirefoxOptions()
options.add_argument("--headless")

def getHrefs(driver):
    # one JS call, so nothing can go stale halfway through
    return driver.execute_script(
        "return Array.from(document.querySelectorAll(arguments[0])).map(a => a.href);",
        cardUrlCSS,
    )

def waitForStableList(wait, driver, before=None):
    """Wait for the card list to differ from `before` (if given), then stop changing."""
    if before is not None:
        wait.until(lambda d: getHrefs(d) != before)

    def stable(d):
        first = getHrefs(d)
        return first if first and first == getHrefs(d) else False

    return wait.until(stable)

def scrapePages(url, numPages=2):
    driver = webdriver.Firefox(options=options)
    try:
        driver.get(url)
        wait = WebDriverWait(driver, 20)

        # wait for first batch, then sort
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, cardUrlCSS)))
        before = getHrefs(driver)
        wait.until(EC.element_to_be_clickable((By.XPATH, sortButtonXPATH))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, bestSellingXPATH))).click()

        current = waitForStableList(wait, driver, before)
        allUrls = list(current)
        print(f"Page 1: {len(current)} cards")

        for page in range(2, numPages + 1):
            nextBtn = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, nextButtonCSS)))
            # JS click avoids "element click intercepted" when the button is below the fold
            driver.execute_script("arguments[0].click();", nextBtn)

            current = waitForStableList(wait, driver, before=current)
            allUrls.extend(current)
            print(f"Page {page}: {len(current)} cards")

        return list(dict.fromkeys(allUrls))   # dedupe, keep order

    except TimeoutException:
        print("Not Found")
        return None
    finally:
        driver.quit()