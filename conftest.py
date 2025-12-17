import time
from idlelib import browser
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService, Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager

# @pytest.fixture(scope="class")
# def setup(request, browser):
#     if browser == 'chrome':
#         driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
#     elif browser == 'firefox':
#         driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
#     elif browser == 'edge':
#         driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()))
#     wait = WebDriverWait(driver, 10)
#     driver.get("https://www.agoda.com/en-in/?site_id=1922885&tag=6f147157-60b8-459f-af1a-9935d44970e9&gad_source=1&gad_campaignid=21035020746&gbraid=0AAAAAD-GdVkrcTdUYZPN-_9MqJhZAmR9W&device=c&network=g&adid=695788229730&rand=924626818609561159&aud=kwd-2230651387&gclid=CjwKCAiAuIDJBhBoEiwAxhgyFjm2yREGY05o5tsbqyujum0wgy2O46_Qdh5JlfkqlvhT0B9yLvmqlhoCQPAQAvD_BwE&checkIn=2025-10-03&checkOut=2025-10-04&adults=2&rooms=1&pslc=1&ds=N%2B42x0SPbcXAniju#")
#     driver.maximize_window()
#     driver.find_element(By.XPATH, "//button[@aria-label='Close']").click()
#     time.sleep(5)
#     request.cls.driver = driver
#     request.cls.wait = wait
#     yield
#     driver.quit()
#
# def pytest_addoption(parser):
#     parser.addoption("--browser")
# @pytest.fixture(scope="class", autouse=True)
# def browser(request):
#     return request.config.getoption("--browser")

@pytest.fixture(scope="class")
def setup(request):
    driver= webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    wait = WebDriverWait(driver, 10)
    driver.get("https://www.agoda.com/en-in/?site_id=1922885&tag=6f147157-60b8-459f-af1a-9935d44970e9&gad_source=1&gad_campaignid=21035020746&gbraid=0AAAAAD-GdVkrcTdUYZPN-_9MqJhZAmR9W&device=c&network=g&adid=695788229730&rand=924626818609561159&aud=kwd-2230651387&gclid=CjwKCAiAuIDJBhBoEiwAxhgyFjm2yREGY05o5tsbqyujum0wgy2O46_Qdh5JlfkqlvhT0B9yLvmqlhoCQPAQAvD_BwE&checkIn=2025-10-03&checkOut=2025-10-04&adults=2&rooms=1&pslc=1&ds=N%2B42x0SPbcXAniju#")
    driver.maximize_window()
    driver.find_element(By.XPATH, "//button[@aria-label='Close']").click()
    time.sleep(5)
    request.cls.driver = driver
    request.cls.wait = wait
    yield
    driver.quit()


#test git bash status

