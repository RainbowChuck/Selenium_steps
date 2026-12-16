import time
import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


def create_driver(browser: str):
    match browser:
        case 'firefox':
            options = webdriver.FirefoxOptions()
            #options.add_argument('--headless')
            driver = webdriver.Firefox(options=options)
        case 'chrome':
            options = webdriver.ChromeOptions()
            #options.add_argument('--headless')
            driver = webdriver.Chrome(options=options)
        case 'edge':
            options = webdriver.EdgeOptions()
            #options.add_argument('--headless')
            driver = webdriver.Edge(options=options)
        case 'safari':
            options = webdriver.SafariOptions()
            driver = webdriver.Safari(options=options)
        case _:
            raise ValueError("неизвестный браузер")

    base_url = 'https://www.saucedemo.com'
    driver.get(base_url)
    driver.set_window_size(1920, 1080)

    user_name = driver.find_element(By.XPATH, '//input[@id="user-name"]')
    user_name.send_keys('standard_user')
    print('Input Login')

    password = driver.find_element(By.XPATH, '//input[@id="password"]')
    password.send_keys('secret_sauce')
    print('Input Password')

    button_login = driver.find_element(By.XPATH, '//input[@id="login-button"]')
    button_login.click()
    print('Click Login Button')

    button_add_backpack = driver.find_element(By.XPATH, '//button[@id="add-to-cart-sauce-labs-backpack"]').click()
    button_add_bike_light = driver.find_element(By.XPATH, '//button[@id="add-to-cart-sauce-labs-bike-light"]').click()
    button_add_t_shirt = driver.find_element(By.XPATH, '//button[@id="add-to-cart-sauce-labs-bolt-t-shirt"]').click()
    button_add_fleece_jacket = driver.find_element(By.XPATH, '//button[@id="add-to-cart-sauce-labs-fleece-jacket"]').click()
    button_add_onesie = driver.find_element(By.XPATH, '//button[@id="add-to-cart-sauce-labs-onesie"]').click()
    button_add_t_shirt_red = driver.find_element(By.XPATH, '//button[@id="add-to-cart-test.allthethings()-t-shirt-(red)"]').click()
    button_cart_link = driver.find_element(By.XPATH, '//a[@data-test="shopping-cart-link"]').click()

    actions = ActionChains(driver)
    element = driver.find_element(By.ID, "item_3_title_link")
    driver.execute_script("window.scrollTo(0, 500);")
    actions.move_to_element(element).perform()

    time.sleep(3)


create_driver('firefox')#input("Введите браузер").lower().strip())

