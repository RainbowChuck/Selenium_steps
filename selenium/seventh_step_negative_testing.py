from selenium import webdriver
from selenium.webdriver.common.by import By


def create_driver(browser: str):
    match browser:
        case 'firefox':
            options = webdriver.FirefoxOptions()
            options.add_argument('--headless')
            driver = webdriver.Firefox(options=options)
        case 'chrome':
            options = webdriver.ChromeOptions()
            options.add_argument('--headless')
            driver = webdriver.Chrome(options=options)
        case 'edge':
            options = webdriver.EdgeOptions()
            options.add_argument('--headless')
            driver = webdriver.Edge(options=options)
        case 'safari':
            options = webdriver.SafariOptions()
            driver = webdriver.Safari(options=options)
        case _:
            raise ValueError("неизвестный браузер")

    base_url = 'https://www.saucedemo.com'
    driver.get(base_url)
    driver.set_window_size(1920, 1080)

    user_name = driver.find_element(By.XPATH, "//*[@id='user-name']") #By.ID, 'user-name'
    user_name.send_keys('standard_user')
    print('Input login')

    password = driver.find_element(By.XPATH, '//input[contains(@id,"password")]') #By.ID, 'password'
    password.send_keys('ashhans')#'secret_sauce')
    print('Input password')

    print(driver.title, driver.current_url)
    button_login = driver.find_element(By.ID, "login-button")
    button_login.click()
    print('Button click')

    print(driver.title, driver.current_url)

    warning_text = driver.find_element(By.XPATH, "//h3[@data-test='error']")
    value_warning_text = warning_text.text
    assert value_warning_text == "Epic sadface: Username and password do not match any user in this service"
    print('Сообщение корректно')

    error_button = driver.find_element(By.XPATH, "//button[@class='error-button']")
    error_button.click()
    print('Error Button click')


create_driver('firefox')#input("Введите браузер").lower().strip())

