import time
from selenium import webdriver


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
        base_url = 'https://www.google.com/'
        driver.get(base_url)
        driver.set_window_size(1920, 1080)
        time.sleep(3)
        print(driver.title, driver.current_url)
    finally:
        driver.quit()


create_driver(input("Введите браузер"))

