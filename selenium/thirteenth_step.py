import time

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

    menu = driver.find_element(By.XPATH, '//button[@id="react-burger-menu-btn"]')
    menu.click()
    print('Click Menu Button')

    time.sleep(1)

    button_logout = driver.find_element(By.XPATH, '//a[@id="logout_sidebar_link"]')
    button_logout.click()
    assert driver.current_url == 'https://www.saucedemo.com/'
    print('Input Logout')

    time.sleep(1)

create_driver('firefox')#input("Введите браузер").lower().strip())

