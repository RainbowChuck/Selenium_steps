import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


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

    time.sleep(3)

    user_name.send_keys(Keys.CONTROL + 'a') #(Keys.COMMAND + 'a') для моего мака
    user_name.send_keys(Keys.DELETE)

    time.sleep(1)

    password = driver.find_element(By.XPATH, '//input[@id="password"]')
    password.send_keys('secret_sauce')
    print('Input Password')

    time.sleep(1)

    password.send_keys(Keys.CONTROL + 'a') #(Keys.COMMAND + 'a') для моего мака
    password.send_keys(Keys.DELETE)

    button_login = driver.find_element(By.XPATH, '//input[@id="login-button"]')
    button_login.click()
    print('Click Login Button')


create_driver('firefox')#input("Введите браузер").lower().strip())

