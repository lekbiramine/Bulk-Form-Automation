import logging
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementNotInteractableException


# logger configuration
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

formatter = logging.Formatter(
    "(%(asctime)s) | %(name)s | %(levelname)s => '%(message)s'"
)

os.makedirs("logs", exist_ok=True)

file_handler = logging.FileHandler("logs/automation.log")
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

logger.addHandler(file_handler)

def init_browser(headless=True):
    options = Options()
    if headless:
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    return driver


def submit_form(driver: WebDriver, record, timeout=10, retries=2) -> bool:
    """
    Fills and submits the demo form for a single record.

    Returns True on success, False after all retries fail.
    """
    for attempt in range(1, retries + 1):
        try:
            driver.get("https://demoqa.com/text-box")
            name_input = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.ID, "userName"))
            )
            name_input.clear()
            name_input.send_keys(
                f"{record['first_name']} {record['last_name']}"
            )

            email_input = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.ID, "userEmail"))
            )
            email_input.clear()
            email_input.send_keys(record["email"])

            current_input = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.ID, "currentAddress"))
            )
            current_input.clear()
            current_input.send_keys(record["current_address"])

            permanent_input = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.ID, "permanentAddress"))
            )
            permanent_input.clear()
            permanent_input.send_keys(record["permanent_address"])

            submit_btn = WebDriverWait(driver, timeout).until(
                EC.element_to_be_clickable((By.ID, "submit"))
            )
            driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
            driver.execute_script("arguments[0].click();", submit_btn)

            WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.ID, "output"))
            )

            logger.info(
                "Record submitted: %s %s",
                record["first_name"],
                record["last_name"],
            )
            return True

        except (
            TimeoutException,
            NoSuchElementException,
            ElementNotInteractableException,
        ) as e:
            if attempt < retries:
                logger.warning(
                    "RETRY %d FAILED | %s %s | %s",
                    attempt,
                    record["first_name"],
                    record["last_name"],
                    str(e),
                )
            else:
                logger.error(
                    "FINAL FAILURE | %s %s | %s",
                    record["first_name"],
                    record["last_name"],
                    str(e),
                )
                return False

    return False