import time
import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By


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

    time.sleep(3)
    now_date = datetime.datetime.now().strftime('%Y.%m.%d-%H.%M.%S')
    name_screenshot = "screenshot" + now_date + ".png"
    driver.save_screenshot('/Users/rainbowchuck/PycharmProjects/Selenium_steps/selenium/screenshots/' + name_screenshot)


create_driver('firefox')#input("Введите браузер").lower().strip())

