import time
from selenium import webdriver
from selenium.webdriver.common.by import By


def create_driver(browser: str):
    match browser:
        case 'firefox':
            options = webdriver.FirefoxOptions()
            driver = webdriver.Firefox(options=options)
        case 'chrome':
            options = webdriver.ChromeOptions()
            driver = webdriver.Chrome(options=options)
        case 'edge':
            options = webdriver.EdgeOptions()
            driver = webdriver.Edge(options=options)
        case 'safari':
            options = webdriver.SafariOptions()
            driver = webdriver.Safari(options=options)
        case _:
            raise ValueError("неизвестный браузер")
    try:
        base_url = 'https://www.saucedemo.com'
        driver.get(base_url)
        driver.set_window_size(1920, 1080)
        user_name = driver.find_element(By.XPATH, "//*[@id='user-name']") #By.ID, 'user-name'
        user_name.send_keys('standard_user')
        password = driver.find_element(By.XPATH, '//input[contains(@id,"password")]') #By.ID, 'password'
        password.send_keys('secret_sauce')
        print(driver.title, driver.current_url)
        button_login = driver.find_element(By.ID, "login-button")
        button_login.click()
        print(driver.title, driver.current_url)

    finally:
        driver.quit()


create_driver('firefox')#input("Введите браузер").lower().strip())

