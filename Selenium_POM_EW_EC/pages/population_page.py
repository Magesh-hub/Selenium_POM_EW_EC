# pages/population_page.py
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PopulationPage:
    def __init__(self, driver):
        self.driver = driver
        self.population_xpath = "//*[@id='content']/div/div/app-page/header/app-asset-title/section/div/app-counter/div/div[1]"

    def open(self):
        self.driver.get(
            "https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live"
        )

    def get_population_count(self):
        # Explicit wait until the counter is visible
        element = WebDriverWait(self.driver, 30).until(
            EC.visibility_of_element_located((By.XPATH, self.population_xpath))
        )
        return element.text
