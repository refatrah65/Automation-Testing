import time
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.window import WindowTypes
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait

#Browser Open
driver = webdriver.Chrome()
driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")
driver.maximize_window()
time.sleep(2)

collapse_open = driver.find_element(By.XPATH, "//button[normalize-space()='Widgets']")
collapse_open.click()
time.sleep(2)

#Accordion
accordion = driver.find_element(By.XPATH, "//a[normalize-space()='Accordion']")
accordion.click()
time.sleep(2)
first_accordion_show = driver.find_element(By.XPATH, "//button[normalize-space()='What is Lorem Ipsum?']")
first_accordion_show.click()
time.sleep(2)
accor_body = driver.find_element(By.XPATH, "//div[@id='collapseTwentyOne']//p[@class='text-justify']")
print(f"Body Message: {accor_body.text}")
first_accordion_close = driver.find_element(By.XPATH, "//button[normalize-space()='What is Lorem Ipsum?']")
first_accordion_close.click()
time.sleep(2)

#Auto Complete
collapse_open = driver.find_element(By.XPATH, "//button[normalize-space()='Widgets']")
collapse_open.click()
time.sleep(2)

auto_complete = driver.find_element(By.XPATH, "//a[normalize-space()='Auto Complete']")
auto_complete.click()
time.sleep(2)

input_tags = driver.find_element(By.ID, "tags")
input_tags.send_keys("Py")
time.sleep(2)

wait_tags = WebDriverWait(driver,10)
wait_tags.until(EC.visibility_of_element_located((By.ID, "ui-id-1")))
suggested_item = driver.find_element(By.XPATH, "//div[contains(@class, 'ui-menu-item-wrapper') and text()='Python']")
print(f"Selected Item: {suggested_item.text}")
suggested_item.click()
time.sleep(2)

#Date Picker
date_picker = driver.find_element(By.XPATH, "//a[normalize-space()='Date Picker']")
date_picker.click()
time.sleep(2)

date_input = driver.find_element(By.XPATH, "//input[@id='datetimepicker1']")
date_input.click()
time.sleep(2)

date_wait = WebDriverWait(driver, 10)
calender_container = date_wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "flatpickr-calendar")))

year_input = calender_container.find_element(By.CLASS_NAME, "cur-year")
year_input.clear()
year_input.send_keys("2015")
time.sleep(2)

month_input = calender_container.find_element(By.CLASS_NAME, "flatpickr-monthDropdown-months")
select_month = Select(month_input)
select_month.select_by_visible_text("January")
time.sleep(2)

day_input = calender_container.find_element(By.CLASS_NAME, "flatpickr-day")
day_input.click()
time.sleep(2)

date_we_get = date_input.get_attribute("value")
print(f"Final Date: {date_we_get}")

#Time Picker
time_input_hour = calender_container.find_element(By.CLASS_NAME, "flatpickr-hour")
time_input_hour.clear()
time_input_hour.send_keys("08")
time.sleep(2)

time_input_minutes = calender_container.find_element(By.CLASS_NAME, "flatpickr-minute")
time_input_minutes.clear()
time_input_minutes.send_keys("30")
time.sleep(2)

time_input_ampm = calender_container.find_element(By.CLASS_NAME, "flatpickr-am-pm")
time_input_ampm.click()
time.sleep(2)

current_hour = time_input_hour.get_attribute("value")
current_minutes = time_input_minutes.get_attribute("value")
current_ampm = time_input_ampm.text

print(f"Final Time: {current_hour}: {current_minutes} {current_ampm}")


#Slider
slider = driver.find_element(By.XPATH, "//a[normalize-space()='Slider']")
slider.click()
time.sleep(2)

slider_element = driver.find_element(By.ID, "ageInputId")
slider_action = ActionChains(driver)
slider_action.click_and_hold(slider_element).move_by_offset(-100, 0).release().perform()
time.sleep(2)
slider_action.click_and_hold(slider_element).move_by_offset(250, 0).release().perform()
time.sleep(2)
slider_value = slider_element.get_attribute("value")
print(f"Slider Value: {slider_value}")

#Progress Bar
progress_bar = driver.find_element(By.XPATH, "//a[normalize-space()='Progress Bar']")
progress_bar.click()
time.sleep(2)

progress_start = driver.find_element(By.ID, "startProgressTimer")
progress_start.click()
time.sleep(6)

#Tabs
tabs = driver.find_element(By.XPATH, "//a[normalize-space()='Tabs']")
tabs.click()
time.sleep(2)

home = driver.find_element(By.ID, "nav-home-tab")
home.click()
time.sleep(2)
home_text = driver.find_element(By.XPATH, "//div[@id='nav-home']//p[@class='text-justify']")
print(f"Home Text: {home_text.text}")
time.sleep(2)

profile = driver.find_element(By.ID, "nav-profile-tab")
profile.click()
time.sleep(2)
profile_text = driver.find_element(By.XPATH, "//p[contains(text(),'It is a long established fact that a reader will b')]")
print(f"Profile Text: {profile_text.text}")
time.sleep(2)

contact = driver.find_element(By.ID, "nav-contact-tab")
contact.click()
time.sleep(2)
contact_text = driver.find_element(By.XPATH, "//p[contains(text(),'There are many variations of passages of Lorem Ips')]")
print(f"Contact Text: {contact_text.text}")
time.sleep(2)

home = driver.find_element(By.ID, "nav-home-tab")
home.click()
time.sleep(2)

#Menu
menu = driver.find_element(By.XPATH, "//a[normalize-space()='Menu']")
menu.click()
time.sleep(2)

dropdown = driver.find_element(By.XPATH, "//a[@role='button']")
dropdown.click()
time.sleep(2)

drop_wait = WebDriverWait(driver, 10)
menu_click = drop_wait.until(EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Something else here']")))
driver.execute_script("arguments[0].style.border='3px solid red'", menu_click) #clickable menu highlight
time.sleep(0.5)
print(f"Clicked Text: {menu_click.text}")
menu_click.click()
time.sleep(2)

#Select Menu
selectable_menu = driver.find_element(By.XPATH, "//a[normalize-space()='Select Menu']")
selectable_menu.click()
time.sleep(2)

multi_select = driver.find_element(By.XPATH, "//span[contains(@class,'mbsc-textfield-tags-placeholder mbsc-ios')]")
multi_select.click()
time.sleep(2)

first_multi_wait = WebDriverWait(driver, 10) #multi select
first_item_to_click = first_multi_wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='option' and normalize-space()='Electronics & Computers']")))
first_item_to_click.click()
time.sleep(1)

second_item_to_click = driver.find_element(By.XPATH, "//div[@role='option' and normalize-space()='Sports & Outdoors']")
driver.execute_script("arguments[0].scrollIntoView(true);", second_item_to_click)
time.sleep(0.5)
driver.execute_script("arguments[0].click();", second_item_to_click)
time.sleep(2)

ActionChains(driver).send_keys(Keys.ESCAPE).perform()
time.sleep(1)
remove_selected_item = driver.find_element(By.CLASS_NAME, "mbsc-textfield-tag-clear")
remove_selected_item.click()
time.sleep(1)

select_one = driver.find_element(By.ID, "inputGroupSelect03") #select one
select_one.click()
time.sleep(2)
Select(select_one).select_by_visible_text("Mr.")
time.sleep(2)

#Window Sroll
window_scroll = driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)

#Scroll Top
scroll_top = driver.find_element(By.XPATH, "//a[normalize-space()='Scoll Top']")
scroll_top.click()
time.sleep(2)
window_scroll_down = driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(2)

top_button = driver.find_element(By.XPATH, "//button[@id='btn-back-to-top']")
top_button.click()
time.sleep(2)

#Scroll Down
scroll_down = driver.find_element(By.XPATH, "//a[normalize-space()='Scoll Down']")
scroll_down.click()
time.sleep(2)

down_button = driver.find_element(By.XPATH, "//a[@class='scrollDown btn btn-primary btn-floating btn-lg']")
down_button.click()
time.sleep(2)

window_scroll_top = driver.execute_script("window.scrollTo(0, 0);")
time.sleep(2)

#Horizontal Scroll
horizontal_scroll = driver.find_element(By.XPATH, "//a[normalize-space()='Horizontal Scroll']")
horizontal_scroll.click()
time.sleep(2)

scrollable_field = driver.find_element(By.CLASS_NAME, "horizan-scroll")
driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", scrollable_field)
time.sleep(2)
print("Up to Down Scroll")

driver.execute_script("arguments[0].scrollLeft = arguments[0].scrollWidth;", scrollable_field)
time.sleep(2)
print("Left to Right Scroll")

driver.execute_script("arguments[0].scrollLeft = 0;", scrollable_field)
time.sleep(2)
print("Right to Left Scroll ")

driver.execute_script("arguments[0].scrollTop = 0", scrollable_field)
time.sleep(2)
print("Down to Up Scroll")

driver.quit()
