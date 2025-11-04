import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

def test_booking_flow(driver):
    file_path = os.path.abspath("skywings.html")
    driver.get("file://" + file_path)

    driver.find_element(By.ID, "name").send_keys("John Doe")
    driver.find_element(By.ID, "from").send_keys("Mumbai")
    driver.find_element(By.ID, "to").send_keys("Delhi")
    driver.find_element(By.ID, "date").send_keys("2025-12-25")

    Select(driver.find_element(By.ID, "class")).select_by_visible_text("Business Class")
    driver.find_element(By.ID, "searchBtn").click()

    Select(driver.find_element(By.ID, "flightList")).select_by_index(0)
    driver.find_element(By.ID, "paymentBtn").click()

    driver.find_element(By.ID, "payBtn").click()

    msg = driver.find_element(By.ID, "summary").text
    assert "Success" in msg


# -------------------- ADDITIONAL TESTS BELOW --------------------

def test_page_loads_with_all_fields(driver):
    file_path = os.path.abspath("skywings.html")
    driver.get("file://" + file_path)

    assert driver.find_element(By.ID, "name").is_displayed()
    assert driver.find_element(By.ID, "from").is_displayed()
    assert driver.find_element(By.ID, "to").is_displayed()
    assert driver.find_element(By.ID, "date").is_displayed()
    assert driver.find_element(By.ID, "class").is_displayed()


def test_select_first_class_option(driver):
    file_path = os.path.abspath("skywings.html")
    driver.get("file://" + file_path)

    Select(driver.find_element(By.ID, "class")).select_by_visible_text("Private Suite")
    selected = Select(driver.find_element(By.ID, "class")).first_selected_option.text
    assert selected == "Private Suite"


def test_fare_updates_when_flight_changes(driver):
    file_path = os.path.abspath("skywings.html")
    driver.get("file://" + file_path)

    driver.find_element(By.ID, "searchBtn").click()
    Select(driver.find_element(By.ID, "flightList")).select_by_index(1)  # Choose second flight
    driver.find_element(By.ID, "paymentBtn").click()

    fare_text = driver.find_element(By.ID, "fare").text
    assert "45999" in fare_text


def test_booking_confirmation_message(driver):
    file_path = os.path.abspath("skywings.html")
    driver.get("file://" + file_path)

    driver.find_element(By.ID, "searchBtn").click()
    driver.find_element(By.ID, "paymentBtn").click()
    driver.find_element(By.ID, "payBtn").click()

    confirmation = driver.find_element(By.ID, "summary").text
    assert "Success" in confirmation


