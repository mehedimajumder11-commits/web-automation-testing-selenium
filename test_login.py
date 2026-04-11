from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("http://localhost/Pet_Adaptation_Vet_Community_Managment_System-main/view/login_form.php")

WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.NAME, 'email')))

try:
    alert = Alert(driver)
    alert.accept()
except:
    pass

email_field = driver.find_element(By.NAME, 'email')
password_field = driver.find_element(By.NAME, 'password')
login_button = driver.find_element(By.NAME, 'submit')

email_field.send_keys('mmhmp40@gmail.com')
password_field.send_keys('mehedi11')
login_button.click()

time.sleep(2)  # Wait for any potential redirection or error message to load

# Check if login failed
if "login_form.php" in driver.current_url:  # If the URL is still the login page, login failed
    print("Login Failed")
else:
    print("Login Successful")

time.sleep(10)
driver.quit()