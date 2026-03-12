import json
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


# load JSON
with open("../data/lca_test_data.json") as f:
    data = json.load(f)


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://flag.dol.gov/dashboard/application/9035")

print("Login manually in browser then press ENTER here")
input()


# select H1B
try:
    h1b = driver.find_element(By.XPATH, "//input[@type='radio']")
    driver.execute_script("arguments[0].click();", h1b)
except:
    pass


time.sleep(2)

# click continue
try:
    continue_btn = driver.find_element(By.XPATH, "//button[contains(.,'Continue')]")
    continue_btn.click()
except:
    pass


def fill_inputs():

    inputs = driver.find_elements(By.XPATH, "//input[not(@type='hidden')]")
    textareas = driver.find_elements(By.XPATH, "//textarea")

    all_fields = inputs + textareas

    json_values = list(data.values())
    index = 0

    for field in all_fields:

        try:
            if field.get_attribute("type") in ["text","tel","number","email"]:

                field.clear()

                if index < len(json_values):
                    field.send_keys(json_values[index])
                    print("Filled:", json_values[index])
                    index += 1

        except:
            pass


# fill form pages
for i in range(20):

    time.sleep(2)

    fill_inputs()

    try:
        btn = driver.find_element(By.XPATH,"//button[contains(.,'Continue')]")
        driver.execute_script("arguments[0].click();", btn)
        print("Next page")

    except:
        print("No more pages")
        break


print("Form filling completed")

input("Press ENTER to close")

driver.quit()