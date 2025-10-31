import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.window import WindowTypes
from selenium.webdriver.common.by import By

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait

#Browser Open
driver = webdriver.Chrome()
driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")
driver.maximize_window()
time.sleep(2)

collapse_open = driver.find_element(By.XPATH, "//button[normalize-space()='Alerts, Frames & Windows']")
collapse_open.click()
time.sleep(2)

#Browser Windows
browser_accordion = driver.find_element(By.XPATH, "//a[normalize-space()='Browser Windows']")
browser_accordion.click()
time.sleep(2)

current_tab = driver.current_window_handle #NEW TAB
print("Current Window Handle: ", current_tab)
driver.find_element(By.XPATH,"//button[@title='New Tab']"). click()
time.sleep(3)
new_tab = driver.window_handles[-1]
driver.switch_to.window(new_tab)
print("New Window Handle: ", driver.title)
time.sleep(3)
driver.close()
driver.switch_to.window(current_tab)
print("Back to main tab:", driver.title)
time.sleep(3)

current_window = driver.current_window_handle #NEW WINDOW
print("Current Window Handle: ", current_window)
clk_btn = driver.find_element(By.XPATH, "//button[normalize-space()='New Window']")
clk_btn.click()
time.sleep(2)
all_window_list = driver.window_handles
new_window = all_window_list[-1]
after_open = driver.switch_to.window
after_open(new_window)
print("New Window Handle: ", driver.title)
time.sleep(3)
driver.close()
driver.switch_to.window(current_window)
print("Back to main tab:", driver.title)
time.sleep(3)

#Alert
alert_accordion = driver.find_element(By.XPATH, "//a[normalize-space()='Alerts']")
alert_accordion.click()
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, "button[onclick='showAlert()']").click() #ALERT
alert = driver.switch_to.alert
time.sleep(3)
alert.accept()
time.sleep(3)

driver.find_element(By.CSS_SELECTOR, "button[onclick='myMessage()']").click() #ALERT_Wait
wait_alert = WebDriverWait(driver, 6)
alert = wait_alert.until(EC.alert_is_present())
time.sleep(3)
alert_text = alert.text
print(f"Alert Text: {alert_text}")
alert.accept()
time.sleep(3)

driver.find_element(By.CSS_SELECTOR, "button[onclick='myDesk()']").click() #Press Button Message
alert = driver.switch_to.alert
time.sleep(3)
alert.dismiss()
time.sleep(3)
print("Desk text: ", driver.find_element(By.ID, "desk").text)
time.sleep(3)

driver.find_element(By.XPATH, "//button[@onclick='myPromp()']").click() #Prompt Message
prompt = driver.switch_to.alert
time.sleep(3)
prompt.send_keys("Selenium Alert Prompt")
time.sleep(3)
print(f"Prompt Message : {prompt.text}")
prompt.accept()
time.sleep(2)

#Iframe
frames_accordion = driver.find_element(By.XPATH, "//a[normalize-space()='Frames']")
frames_accordion.click()
time.sleep(2)

driver.switch_to.frame(0) #iframe-1
time.sleep(2)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)
driver.execute_script("window.scrollTo(0, 0);")
time.sleep(2)
current_tab_frame = driver.current_window_handle
link_element = driver.find_element(By.LINK_TEXT, "Selenium Tutorial")
link_element.click()
time.sleep(2)
new_tab_frame = driver.window_handles[-1]
driver.switch_to.window(new_tab_frame)
time.sleep(2)
driver.close()
driver.switch_to.window(current_tab_frame)
driver.switch_to.parent_frame()
list = driver.find_elements(By.TAG_NAME, "a")
for link in list:
    print(link.text, "new tab", link.get_attribute("href"))
time.sleep(2)


driver.switch_to.frame(1) #iframe-1
time.sleep(3)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2);")
time.sleep(2)
current_tab_frame = driver.current_window_handle
link_element = driver.find_element(By.LINK_TEXT, "Selenium Tutorial")
link_element.click()
time.sleep(2)
new_tab_frame = driver.window_handles[-1]
driver.switch_to.window(new_tab_frame)
time.sleep(2)
driver.close()
driver.switch_to.window(current_tab_frame)
driver.switch_to.parent_frame()
text_print = driver.find_element(By.XPATH, "/html/body/main/div/div/div[2]/h1")
print(text_print.text)


#Nestedframe
Nested_frames_accordion = driver.find_element(By.XPATH, "//a[normalize-space()='Nested Frames']")
Nested_frames_accordion.click()
time.sleep(2)

wait = WebDriverWait(driver, 20)
wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "frame1")))
time.sleep(2)
tag_name = driver.find_element(By.TAG_NAME, "h1")
print(f"print h1 text: {tag_name.text}")
time.sleep(2)
driver.switch_to.default_content()
print("Back to main content")

#Modal Dialogs
modal_dialog = driver.find_element(By.XPATH, "//a[normalize-space()='Modal Dialogs']")
modal_dialog.click()
time.sleep(2)

small_modal = driver.find_element(By.XPATH, "//button[normalize-space()='Small Modal']") #small modal button click
small_modal.click()
time.sleep(2)
small_modal_wait = WebDriverWait(driver, 10) #wait to find small modal
small_modal_open = small_modal_wait.until(EC.visibility_of_element_located((By.ID, "exampleModalSm"))) #display small modal
modal_body_element = driver.find_element(By.CLASS_NAME, "modal-body")
print(f"Print element: {modal_body_element.text}")
time.sleep(2)
small_modal_button_close = small_modal_open.find_element(By.XPATH, ".//button[text()='Close']")
small_modal_button_close.click()
time.sleep(2)

large_modal = driver.find_element(By.XPATH, "//button[normalize-space()='Large Modal']")
large_modal.click()
time.sleep(2)
large_modal_wait = WebDriverWait(driver, 10)
large_modal_open = large_modal_wait.until(EC.visibility_of_element_located((By.ID, "exampleModalLg")))
modal_body_lg_element = driver.find_element(By.CLASS_NAME, "modal-body")
print(f"Print element: {modal_body_lg_element.text}")
time.sleep(2)
large_modal_button_close = large_modal_open.find_element(By.XPATH, ".//button[text()='Close']")
large_modal_button_close.click()
time.sleep(2)

driver.quit()