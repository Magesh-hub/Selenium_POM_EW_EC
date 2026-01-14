# tests/test_population.py
import time
import pytest
from pages.population_page import PopulationPage

def test_population_counter(setup):
    driver = setup
    page = PopulationPage(driver)
    page.open()

    try:
        while True:
            population = page.get_population_count()
            print("Current World Population:", population)
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nStopped by user (CTRL+C).")
