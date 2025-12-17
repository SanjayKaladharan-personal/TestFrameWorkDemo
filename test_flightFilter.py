import pytest
from selenium.webdriver.common.by import By
import time
from Base.baseDriver import dynamic_scroll
from testcases.test_flightsearch import Testflightsearch


@pytest.mark.usefixtures("setup")

class TestflightFilter:
    
    def test_filters(self):
        search_Flight= Testflightsearch(self.driver)
        search_Flight.test_roundtrip()
        search_Flight.test_departure_location("Chennai")
        search_Flight.test_destination_location("dubai")
        search_Flight.test_dates()

        self.driver.find_element(By.XPATH, "//p[contains(@class,'sc-dmqHEX Typographystyled__TypographyStyled-sc-1uoovui-0 czWcZb labmSd')][normalize-space()='Economy']").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//button[@data-action='select-business']").click()
        time.sleep(5)
        self.driver.find_element(By.XPATH, "//button[contains(@data-element-name,'flight-olsb-search-button')]").click()
        time.sleep(3)
        BD= dynamic_scroll(self.driver)
        BD.test_dynamic_scroll()


