import re
import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

# SETUP 
driver = webdriver.Chrome()
driver.maximize_window()

# REGISTRATION PAGE 
driver.get("https://authorized-partner.vercel.app/")
wait = WebDriverWait(driver, 60)

#  CLICK "Get Started" 
get_started_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[contains(text(), 'Get Started') or contains(@class, 'bg-primary')]")))

driver.execute_script("arguments[0].scrollIntoView(true);", get_started_btn)
get_started_btn.click()

# Agree AND CONTINUE 
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@id='remember']"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Continue')]"))).click()

# PERSONAL INFO 
first_name_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='firstName']")))
first_name_input.send_keys("Tina")

last_name_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='lastName']")))
last_name_input.send_keys("Shrestha")

email_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='email']")))
email = f"testjina{random.randint(1000, 9999)}@yopmail.com"
email_input.send_keys(email)
print(f"Using email: {email}")

phone_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='phoneNumber']")))
phone_input.send_keys("66666665")

password_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='password']")))
password_input.send_keys("Password@123")

confirm_password_input = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='confirmPassword']")))
confirm_password_input.send_keys("Password@123")

next_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
next_btn.click()

# HANDLE "EMAIL ALREADY EXISTS" POP-UP
try:
    email_exists_pop_up = WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located((By.XPATH, "//div[contains(text(),'Email already exists')]"))
    )
    print("Email already exists pop-up detected.")
    close_button = driver.find_element(By.XPATH, "//button[contains(text(),'Close')]")
    close_button.click()
    print("Pop-up closed.")
    next_btn.click()
except Exception as e:
    print("No email pop-up or error:", e)

# Verify btn
verify_button = WebDriverWait(driver, 5).until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Verify Code')]"))
)
verify_button.click()
print("Verify Code button clicked. OTP should be sent now.")

# YOPMAIL 
driver.execute_script("window.open('');")
driver.switch_to.window(driver.window_handles[1])
driver.get("https://yopmail.com/wm")
time.sleep(5)

driver.find_element(By.ID, "login").send_keys("testjina", Keys.ENTER)
time.sleep(5)

driver.switch_to.frame("ifinbox")
driver.find_element(By.XPATH, "//div[@class='m']").click()
time.sleep(5)

driver.switch_to.default_content()
driver.switch_to.frame("ifmail")
email_text = driver.find_element(By.TAG_NAME, "body").text
otp = re.search(r"\b\d{6}\b", email_text).group()
print(f"OTP FOUND: {otp}")

# Enter OTP
driver.switch_to.default_content()
driver.switch_to.window(driver.window_handles[0])

# OTP input 
otp_boxes = WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.XPATH, "//input[@maxlength='1']"))  # Looking for text-type input boxes
)

otp = "192244"
for i in range(6):
    otp_boxes[i].send_keys(otp[i])

# Ensure that OTP input fields are visible
for i, box in enumerate(otp_boxes):
    if i < len(otp):  # Ensure we only fill the digits of the OTP
        box.clear()  
        box.send_keys(otp[i])

# Verify btn
verify_code_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Verify Code')]"))
)
verify_code_button.click()  # Click "Verify Code" again after entering OTP
print("Verify Code button clicked again after entering OTP.")

# ----------------- CLOSE BROWSER -----------------
driver.quit()