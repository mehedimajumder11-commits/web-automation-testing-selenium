from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("http://localhost/Pet_Adaptation_Vet_Community_Managment_System-main/view/vet-community.php")

    driver.find_element(By.NAME, 'full-name').send_keys('Test User')
    driver.find_element(By.NAME, 'contact').send_keys('123456789')
    driver.find_element(By.NAME, 'email').send_keys('testuser@example.com')
    driver.find_element(By.NAME, 'pet-type').send_keys('Dog')
    driver.find_element(By.NAME, 'address').send_keys('Fever')

    driver.find_element(By.NAME, 'submit').click()

    info = driver.page_source

    if "request has been submitted" in info.lower():
        print("Vet request submitted successfully")
    else:
        print("Vet request submission failed")

except Exception as e:
    print("Error during vet request submission:", e)

input("Press Enter to close browser...")
driver.quit()