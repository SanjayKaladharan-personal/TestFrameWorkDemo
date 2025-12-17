import pytest
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from Base import baseDriver
from datetime import date, timedelta

@pytest.mark.usefixtures("setup")
class Testflightsearch:
    def __init__(self,driver):
        self.driver = driver

    #Locators
    Flights_tab = "//li[@id='tab-flight-tab']//div[contains(@class,'Box-sc-kv6pi1-0 iPYCUf LinkComponent__Label')]//div[contains(@class,'')]"
    Round_trip = "//button[contains(@aria-pressed,'false')]"
    Departure_location_Search = "//input[@id='flight-origin-search-input']"
    Departure_location_select = "//li[@aria-label='Airport Chennai International Airport']//span[@class='Suggestion__text']"
    Destination_location_Search = "//input[@id='flight-destination-search-input']"
    Destination_location_select = "//span[normalize-space()='Hamad International Airport']"
    Departure_date = "//div[@aria-label='Wed Dec 17 2025 ']//span[@class='PriceSurgePicker-Day__label PriceSurgePicker-Day__label--wide'][normalize-space()='17']"
    Return_date = "//div[@aria-label='Thu Jan 15 2026 ']//span[@class='PriceSurgePicker-Day__label PriceSurgePicker-Day__label--wide'][normalize-space()='15']"
    Flight_Search = "//span[@class='Spanstyled__SpanStyled-sc-16tp9kb-0 bXsPY kite-js-Span ']"

    def test_roundtrip(self):
        self.driver.find_element(By.XPATH, self.Flights_tab).click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.Round_trip).click()
        time.sleep(2)
    def test_departure_location(self, departure):
        flying_from= self.driver.find_element(By.XPATH, self.Departure_location_Search)
        flying_from.click()
        flying_from.send_keys(departure + Keys.ENTER)
        #time.sleep(2)
        #airport = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.Departure_location_select)))
        #airport.click()
        time.sleep(2)
    def test_destination_location(self, destination):
        flying_to = self.driver.find_element(By.XPATH, self.Destination_location_Search)
        flying_to.click()
        flying_to.send_keys(destination + Keys.ENTER)
        #time.sleep(2)
        #airport2= WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.Destination_location_select)))
        #airport2.click()
        time.sleep(2)

    def test_dates(self):
        departure_date= self.driver.find_element(By.XPATH, self.Departure_date)
        departure_date.click()
        time.sleep(2)
        return_date= self.driver.find_element(By.XPATH, self.Return_date)
        return_date.click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, self.Flight_Search).click()
        time.sleep(5)