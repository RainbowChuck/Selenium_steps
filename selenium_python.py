from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from webdriver_manager.firefox import GeckoDriverManager


#Попробовал вариант для Сафари
# options = webdriver.SafariOptions()
# driver = webdriver.Safari()#options=options)
# base_url = 'https://www.google.com/'
# driver.get(base_url)
# driver.set_window_size(1920, 1080)
# # input("Enter any key to continue...")
# driver.close()


#Пример, который взят из ролика
# options = webdriver.ChromeOptions()
# options.add_experimental_option("detach", True)
# driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))
# base_url = 'https://www.saucedemo.com/'
# driver.get(base_url)
# driver.set_window_size(1920, 1080)


# Вариант для firefox
# options = webdriver.FirefoxOptions()
# driver = webdriver.Firefox(options=options, service=FirefoxService(GeckoDriverManager().install()))
# base_url = 'https://www.google.com/'
# driver.get(base_url)
# driver.set_window_size(1920, 1080)
# input("Enter any key to continue...")
# driver.close()


#Версия для edge
driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
base_url = 'https://www.google.com/'
driver.get(base_url)
driver.set_window_size(1920, 1080)
input("Enter any key to continue...")
driver.close()