import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.window import WindowTypes
from selenium.webdriver.common.by import By

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait

driver =webdriver.Chrome()
driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")
driver.maximize_window()
time.sleep(2)


#Text Box
driver.find_element(By.CSS_SELECTOR, "button[data-bs-target='#collapseOne']").click()
time.sleep(2)
driver.find_element(By.XPATH, "//a[@href='text-box.php']").click()
time.sleep(2)
driver.find_element(By.ID, "fullname").send_keys("Refat Rahman")
driver.find_element(By.ID, "email").send_keys("abc@mail.com")
driver.find_element(By.ID, "address").send_keys("145/8, Matikata, Dhaka, Bangladesh")
driver.find_element(By.ID, "password").send_keys("123456")
driver.find_element(By.CSS_SELECTOR, "input[value='Submit']").click()
time.sleep(3)

#Check Box
driver.find_element(By.CSS_SELECTOR, "button[data-bs-target='#collapseOne']").click()
time.sleep(2)
driver.find_element(By.XPATH, "//a[normalize-space()='Check Box']").click()
time.sleep(2)

wait1 = WebDriverWait(driver, 10)
chk_box = wait1.until(EC.element_to_be_clickable((By.XPATH, "//body/main/div[@class='container']/div[@class='row d-flex justify-content-center logindiv bg-white rounded']/div[@class='col-md-8 col-lg-8 col-xl-8']/div[@class='tree_main']/ul[@id='bs_main']/li[@id='bs_1']/span[1]")))
chk_box.click()
time.sleep(3)
sub_chk_box = wait1.until(EC.element_to_be_clickable((By.XPATH, "//li[@id='bf_1']//span[@class='plus']")))
sub_chk_box.click()
time.sleep(3)
driver.find_element(By.ID, "c_io_1").click()
time.sleep(3)
driver.find_element(By.XPATH, "//input[@id='c_bs_1']").click()
time.sleep(3)
sub_chk_box = wait1.until(EC.element_to_be_clickable((By.XPATH, "//li[@id='bf_1']//span[@class='plus minus']")))
sub_chk_box.click()
time.sleep(3)
chk_box = wait1.until(EC.element_to_be_clickable((By.XPATH, "//body/main/div[@class='container']/div[@class='row d-flex justify-content-center logindiv bg-white rounded']/div[@class='col-md-8 col-lg-8 col-xl-8']/div[@class='tree_main']/ul[@id='bs_main']/li[@id='bs_1']/span[1]")))
chk_box.click()
time.sleep(3)

#Radio Button
driver.find_element(By.XPATH, "//a[normalize-space()='Radio Button']").click()
time.sleep(2)

driver.find_element(By.XPATH, "//input[@value='igottwo']").click()
time.sleep(3)
driver.find_element(By.XPATH, "//input[@value='igotthree']").click()
time.sleep(3)

#Web Tables
driver.find_element(By.XPATH, "//a[normalize-space()='Web Tables']").click() #modal_login_form
time.sleep(3)
driver.find_element(By.CSS_SELECTOR, "button[class='btn btn-primary']").click()
time.sleep(3)

first_name_field = driver.find_element (By.ID, "firstname")
first_name_field.send_keys("Tanjil")
last_name_field = driver.find_element(By.ID, "lastname")
last_name_field.send_keys("Hasan")
email_field = driver.find_element(By.ID, "email")
email_field.send_keys("tanjil.hasan@mail.com")
age_field = driver.find_element(By.ID, "age")
age_field.send_keys("3000")
salary_field = driver.find_element(By.ID, "salary")
salary_field.send_keys("20000000000000000000000000000")
department_field = driver.find_element(By.ID, "deparment")
department_field.send_keys("IT")
time.sleep(3)
submit = driver.find_element(By.CSS_SELECTOR, "#RegisterForm > div.modal-footer > input")
submit.click()

#Buttons
driver.find_element(By.CSS_SELECTOR, "button[data-bs-target='#collapseOne']").click()
time.sleep(2)
driver.find_element(By.XPATH, "//a[normalize-space()='Buttons']").click()
time.sleep(2)

driver.find_element(By.XPATH, "//button[normalize-space()='Click Me']").click() #Left click
time.sleep(3)
right_target = driver.find_element(By.XPATH, "//button[normalize-space()='Right Click Me']") #Right click
ActionChains(driver).context_click(right_target).perform()
time.sleep(3)
driver.find_element(By.TAG_NAME, "body").click()
time.sleep(3)
target  = driver.find_element(By.XPATH, "//button[normalize-space()='Double Click Me']") #Double click
ActionChains(driver).double_click(target).perform()
time.sleep(3)

#Links
currentTab = driver.current_window_handle
print("Current Window Handle: ", currentTab)
driver.find_element(By.XPATH, "//a[normalize-space()='Links']").click()
time.sleep(2)
driver.find_element(By.XPATH, "//a[normalize-space()='Home']").click()
time.sleep(3)
newTab = driver.window_handles[-1]
driver.switch_to.window(newTab)
print("In New Tab:", driver.title)
time.sleep(3)
driver.close()
driver.switch_to.window(currentTab)
print("Back to main tab:", driver.title)
time.sleep(3)
# currentWindow = driver.current_window_handle
# print('Current Window Handle: ', currentWindow)
# driver.switch_to.new_window(WindowTypes.TAB)
# driver.get("https://www.tutorialspoint.com/selenium/practice/links.php")
# driver.switch_to.window(currentWindow)
# time.sleep(2)
# driver.find_element(By.XPATH, "//a[@id='unauthorized']").click()
# time.sleep(3)
#print_all_links
links = driver.find_elements(By.TAG_NAME, "a")
for link in links:
    print(link.text, "new tab", link.get_attribute("href"))
time.sleep(3)

#Broken Links - Images
driver.find_element(By.XPATH, "//a[normalize-space()='Broken Links - Images']").click()
time.sleep(2)
driver.find_element(By.XPATH, "//a[normalize-space()='Click Here for Broken Link']").click()
time.sleep(3)
driver.find_element(By.XPATH, "//a[normalize-space()='Go Back']").click()
currentWindow = driver.current_window_handle
# print("Current Window Handle: " , currentWindow)
# driver.switch_to.new_window(WindowTypes.TAB)
# driver.get("https://www.tutorialspoint.com/selenium/practice/broken-links.php")
# driver.switch_to.window(currentWindow)
time.sleep(3)

#Upload & Download
driver.find_element(By.CSS_SELECTOR, "a[href='upload-download.php']").click()
time.sleep(2)
driver.find_element(By.ID, "downloadButton").click()
time.sleep(3)

link_element = driver.find_element(By.LINK_TEXT, "Download") #Print link text and link
link_text = link_element.text
link_url = link_element.get_attribute("href")
print("Text: ", link_text, " ", "Url: ", link_url)
time.sleep(3)

driver.find_element(By.ID, "uploadFile").send_keys(r"C:\Users\refat\OneDrive\Desktop\image.png") #Select a File to Upload
time.sleep(3)

#Dynamic Properties
driver.find_element(By.XPATH, "//a[normalize-space()='Dynamic Properties']").click()
time.sleep(2)
driver.find_element(By.ID, "colorChange"). click()
time.sleep(6)
driver.quit()