from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("http://localhost/Pet_Adaptation_Vet_Community_Managment_System-main/view/categories.php")

try:
    print("Testing Fish category navigation...")

    # Locate the <a> using Fish text
    fish_link = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//h3[text()='Fish']/ancestor::a")
        )
    )

    # Safe click
    driver.execute_script("arguments[0].click();", fish_link)

    # Wait a bit
    wait.until(lambda d: True)

    current_url = driver.current_url

    if "category-fish.php" in current_url:
        print("Fish category redirected successfully")
    else:
        print("Fish category did NOT redirect")

except Exception as e:
    print("Error:", e)

input("Press Enter to close...")
driver.quit()