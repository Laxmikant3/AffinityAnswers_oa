from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

URL = "https://www.olx.in/items/q-car-cover?isSearchCall=true"

def scroll_page(driver, n=6):

    for _ in range(n):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(1.5)

def scrape_car_covers():

    options = webdriver.ChromeOptions()


    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(URL)

    wait = WebDriverWait(driver, 40)


    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))


    scroll_page(driver)


    selectors = [
        '//li[@data-aut-id="itemBox"]',
        '//div[@data-aut-id="itemBox"]',
        '//li[contains(@class,"_")]',
    ]

    ads = []
    for sel in selectors:
        found = driver.find_elements(By.XPATH, sel)
        if found:
            ads = found
            break

    if not ads:
        
        print("OLX blocked automated listing rendering on this session.")
        print("Re-run the script once more or change network/IP if this happens.")
        driver.quit()
        return

    rows = []

    for ad in ads[:5]:
        try:
            title = ad.find_element(By.XPATH,'.//span[@data-aut-id="itemTitle"]').text
        except:
            title = "N/A"

        try:
            price = ad.find_element(By.XPATH,'.//span[@data-aut-id="itemPrice"]').text
        except:
            price = "N/A"

        try:
            desc = ad.find_element(By.XPATH,'.//span[@data-aut-id="itemDetails"]').text
        except:
            desc = "N/A"

        rows.append([title, price, desc])

    driver.quit()

    df = pd.DataFrame(rows, columns=["Title","Price","Description"])
    
    print(df.to_string(index=False))


if __name__ == "__main__":
    scrape_car_covers()
