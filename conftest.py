import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

import config
from pages.password_page import PasswordPage


def _get_chromedriver_path():
    # wdm 4.0.1 returns the wrong file for Chrome 115+ zips; the real exe is in the same dir
    resolved = ChromeDriverManager().install()
    exe = os.path.join(os.path.dirname(resolved), "chromedriver.exe")
    return exe if os.path.exists(exe) else resolved


@pytest.fixture(scope="session")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    service = Service(_get_chromedriver_path())
    driver = webdriver.Chrome(service=service, options=options)

    driver.get(config.STORE_URL)

    if "password" in driver.current_url:
        PasswordPage(driver).unlock(config.STORE_PASSWORD)
        WebDriverWait(driver, config.BROWSER_TIMEOUT).until(
            lambda d: "password" not in d.current_url
        )

    yield driver
    driver.quit()
