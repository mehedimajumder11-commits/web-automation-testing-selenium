from io import Writer
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("http://localhost/Pet_Adaptation_Vet_Community_Managment_System-main/view/register_form.php")

driver.maximize_window()

name= driver.find_element(By.NAME,'name').send_keys("Mehedi Hasan12")
email=driver.find_element(By.NAME,'email').send_keys("mehedi.hasan12@example.com")
password=driver.find_element(By.NAME,'password').send_keys("mehedi123")
confirm_password=driver.find_element(By.NAME,'cpassword').send_keys("mehedi123")
user_type=driver.find_element(By.NAME,'user_type').send_keys("user")
btn=driver.find_element(By.NAME,'submit').click()
time.sleep(2)

# if "register_form.php" in driver.current_url:
#     print("Registration Failed")
# else:
#     print("Registration Successful")

info= driver.page_source
if "user already exist!" in info:
    print("Registration failed (user already exists)") 
else:    print("Registration Successful")

driver.quit()