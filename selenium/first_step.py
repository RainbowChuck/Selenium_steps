from selenium import webdriver


def create_driver():
    options = webdriver.FirefoxOptions()
    driver = webdriver.Firefox(options=options)

    base_url = 'https://www.saucedemo.com'
    driver.get(base_url)
    driver.set_window_size(1920, 1080)


create_driver()