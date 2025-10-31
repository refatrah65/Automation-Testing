import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")
driver.maximize_window()
time.sleep(3)

#Practice Form
driver.find_element(By.NAME, "name").send_keys("Refat")
driver.find_element(By.NAME, "email").send_keys("refat123@gmail.com")
time.sleep(2)

driver.find_element(By.XPATH, "//input[@id='gender']").click()
time.sleep(2)

number = "01598975333"
driver.find_element(By.ID, "mobile").send_keys(number)
time.sleep(2)

dob = driver.find_element(By.ID, "dob")
dob.send_keys("10/25/2025")
time.sleep(2)

driver.find_element(By.ID, "subjects").send_keys("Computer Science")
time.sleep(2)

driver.find_element(By.XPATH, "//input[@id='hobbies']").click()
time.sleep(2)

image_path = r"C:\Users\refat\OneDrive\Desktop\image.png"
file_input = driver.find_element(By.ID, "picture")
file_input.send_keys(image_path)
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, "body > main:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(2) > form:nth-child(1) > div:nth-child(10) > div:nth-child(2) > textarea:nth-child(1)").send_keys("Village: Kalimeshor")
time.sleep(2)

state_element = driver.find_element(By.ID, "state") #element locate করা
state_dropdown = Select(state_element) #object তৈরি করা
state_dropdown.select_by_visible_text("Haryana") #Option select করা visible text দিয়ে
time.sleep(1)

state_element = driver.find_element(By.ID, "city") #element locate করা
state_dropdown = Select(state_element) #object তৈরি করা
state_dropdown.select_by_visible_text("Agra") #Option select করা visible text দিয়ে
time.sleep(3)

driver.find_element(By.XPATH, "//input[@value='Login']").click()
time.sleep(3)

driver.find_element(By.XPATH, "//a[normalize-space()='Login']").click()
time.sleep(2)
driver.find_element(By.ID, "email").send_keys("refat123@gmail.com")
driver.find_element(By.ID, "password").send_keys("123456")
time.sleep(1)
driver.find_element(By.XPATH, "//input[@value='Login']").click()
time.sleep(5)

wait = WebDriverWait(driver, 10)
accordion_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Forms']")))# Accordion open
accordion_button.click()
time.sleep(3)
driver.find_element(By.XPATH, "//a[normalize-space()='Register']").click()
time.sleep(3)

driver.find_element(By.ID, "firstname").send_keys("Refat")
driver.find_element(By.ID, "lastname").send_keys("Rahman")
driver.find_element(By.ID, "username").send_keys("ref159")
driver.find_element(By.XPATH, "//input[@id='password']").send_keys("123456")
driver.find_element(By.XPATH, "//input[@value='Register']").click()


driver.quit()

