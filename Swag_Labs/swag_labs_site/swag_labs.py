import time
from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
driver.maximize_window()

#Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
time.sleep(3)
driver.find_element(By.ID, "login-button").click()
time.sleep(5)

# Add Product
driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
driver.execute_script("window.scrollBy({top: 1000, behavior: 'smooth'});") # Scroll down 1000 pixels
time.sleep(2)
driver.find_element(By.ID, "add-to-cart-test.allthethings()-t-shirt-(red)").click()
time.sleep(2)
driver.execute_script("window.scrollTo({top: 0, behavior: 'smooth'});") #Scroll up
time.sleep(5)

#show Cart
driver.find_element(By.CLASS_NAME, "shopping_cart_container").click()
time.sleep(5)

#continue shopping
driver.find_element(By.ID, "continue-shopping").click()
time.sleep(2)
driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt").click()
time.sleep(3)
driver.find_element(By.CLASS_NAME, "shopping_cart_container").click()
time.sleep(3)
driver.find_element(By.ID, "checkout").click()
time.sleep(5)

#checkout
driver.find_element(By.ID, "first-name").send_keys("Al")
time.sleep(2)
driver.find_element(By.ID, "last-name").send_keys("Amin")
time.sleep(2)
driver.find_element(By.ID, "postal-code").send_keys(1704)
time.sleep(2)
driver.find_element(By.ID, "continue").click()
time.sleep(2)

#finish
driver.execute_script("window.scrollBy({top: 1000, behavior: 'smooth'});") # Scroll down 1000 pixels
time.sleep(2)
driver.find_element(By.XPATH, "//button[@id='finish']").click()
time.sleep(3)
driver.find_element(By.XPATH, "//button[@id='back-to-products']").click()
time.sleep(2)

#Logout
driver.find_element(By.ID, "react-burger-menu-btn").click()
time.sleep(2)
driver.find_element(By.ID, "logout_sidebar_link").click()
driver.quit()