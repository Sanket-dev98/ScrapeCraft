from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ---------------- SCROLL ----------------

def scroll_down(driver):
    driver.execute_script("window.scrollBy(0, 500);")


def scroll_to_bottom(driver):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")


# ---------------- CLICK ----------------

def click_element(driver, by, value):
    element = driver.find_element(by, value)
    element.click()


# ---------------- ENTER TEXT ----------------

def enter_text(driver, by, value, text):
    element = driver.find_element(by, value)
    element.clear()
    element.send_keys(text)


# ---------------- WAIT ----------------

def wait_for_element(driver, by, value, timeout=10):
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((by, value))
    )


# ---------------- HOVER ----------------

def hover_element(driver, by, value):
    element = driver.find_element(by, value)
    actions = ActionChains(driver)
    actions.move_to_element(element).perform()