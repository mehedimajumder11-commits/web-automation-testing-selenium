from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("http://localhost/Pet_Adaptation_Vet_Community_Managment_System-main/view/adopt.php")

try:
    # Fill form
    wait.until(EC.visibility_of_element_located((By.NAME, 'full-name')))
    driver.find_element(By.NAME, 'full-name').send_keys('Test User')
    driver.find_element(By.NAME, 'contact').send_keys('+88016123456789')
    driver.find_element(By.NAME, 'email').send_keys('testuser@example.com')
    driver.find_element(By.NAME, 'address').send_keys('Flat No, House No, Area, City')

    # Submit
    driver.find_element(By.NAME, 'submit').click()

    page = driver.page_source

    if "Adoption request submitted successfully" in page:
        print("Adoption Successful")
    else:
        print("Adoption Failed (message not found)")

except Exception as e:
    print("Error:", e)

finally:
    input("Press Enter to close...")
    driver.quit()