import os
from datetime import datetime


def take_screenshot(driver, filename=None):

    # create folder if not exists
    folder = "data/screenshots"
    os.makedirs(folder, exist_ok=True)

    # generate filename if not given
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"

    path = os.path.join(folder, filename)

    # take screenshot
    driver.save_screenshot(path)

    return path