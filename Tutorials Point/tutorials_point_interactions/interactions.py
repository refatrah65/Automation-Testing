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
driver.implicitly_wait(10)
driver.maximize_window()
time.sleep(2)

collapse_open = driver.find_element(By.XPATH, "//button[normalize-space()='Interaction']")
collapse_open.click()
time.sleep(2)

#Sortable
sortable = driver.find_element(By.XPATH, "//a[normalize-space()='Sortable']")
sortable.click()
time.sleep(2)

source_row = driver.find_element(By.XPATH, "//td[normalize-space()='1']//span[@class='glyphicon glyphicon-move']//*[name()='svg']") #List
target_row = driver.find_element(By.XPATH, "//td[normalize-space()='3']//span[@class='glyphicon glyphicon-move']//*[name()='svg']")
#ActionChains(driver).drag_and_drop(source_row, target_row).perform()
ActionChains(driver).click_and_hold(source_row).move_to_element(target_row).move_by_offset(0, 1).pause(0.5).release().perform()
time.sleep(2)
print("Row Successfully drag and drop")


click_grid = driver.find_element(By.XPATH, "//button[@id='nav-profile-tab']")
click_grid.click()
time.sleep(2)

source_column = driver.find_element(By.XPATH, "//h3[normalize-space()='Thumbnail label 1']")
target_column = driver.find_element(By.XPATH, "//h3[normalize-space()='Thumbnail label 3']")
ActionChains(driver).click_and_hold(source_column).move_to_element(target_column).move_by_offset(0, 1).pause(0.5).release().perform()
source_column_now = driver.find_element(By.XPATH, "//h3[normalize-space()='Thumbnail label 3']")
target_column_now = driver.find_element(By.XPATH, "//h3[normalize-space()='Thumbnail label 6']")
ActionChains(driver).click_and_hold(source_column_now).move_to_element(target_column_now).move_by_offset(0, 1).pause(0.5).release().perform()
time.sleep(2)
print("Column Successfully drag and drop")

#Selectable
selectable = driver.find_element(By.XPATH, "//a[normalize-space()='Selectable']")
selectable.click()
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, "div[id='nav-home'] li:nth-child(5)").click()
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "div[id='nav-home'] li:nth-child(1)").click()
time.sleep(2)

click_select_grid = driver.find_element(By.XPATH, "//button[@id='nav-profile-tab']")
click_select_grid.click()
time.sleep(2)

driver.find_element(By.CSS_SELECTOR, "div[id='nav-profile'] li:nth-child(2)").click()
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "div[id='nav-profile'] li:nth-child(5)").click()
time.sleep(2)

#Resizable
resizeable = driver.find_element(By.XPATH, "//a[normalize-space()='Resizable']")
resizeable.click()
time.sleep(2)

first_resizeable = driver.find_element(By.XPATH, "//div[@class='both selector']")
new_width = "580px"
new_height = "280px"
driver.execute_script(f"arguments[0].style.width='{new_width}'; arguments[0].style.height='{new_height}';", first_resizeable)
time.sleep(2)
driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", first_resizeable)
time.sleep(2)
driver.execute_script("arguments[0].scrollTop = 0", first_resizeable)

#Droppable
droppable = driver.find_element(By.XPATH, "//a[normalize-space()='Droppable']")
droppable.click()
time.sleep(2)

source = driver.find_element(By.ID, "draggable")
target = driver.find_element(By.ID, "droppable")
ActionChains(driver).drag_and_drop(source, target).perform()
print(f"Drop Text: {target.text}")
time.sleep(3)

nxt_tab = driver.find_element(By.XPATH, "//body//main//button[2]")
nxt_tab.click()
time.sleep(1)

nxt_tab_source = driver.find_element(By.XPATH, "//div[@id='div2']")
nxt_tab_target = driver.find_element(By.XPATH, "//div[@id='div1']")
ActionChains(driver).drag_and_drop(nxt_tab_source, nxt_tab_target).perform()
print(f"Drop Text: {nxt_tab_target.text}")
time.sleep(3)

#Draggable
draggable = driver.find_element(By.XPATH, "//a[normalize-space()='Dragabble']")
draggable.click()
time.sleep(2)

simple_draggable = driver.find_element(By.ID, "draggables") #Simple
ActionChains(driver).drag_and_drop_by_offset(simple_draggable, 100, 50).perform()
ActionChains(driver).drag_and_drop_by_offset(simple_draggable, 50, 100).perform()
time.sleep(2)

axis_restricted = driver.find_element(By.XPATH, "//body//main//button[2]") #Axis restricted
axis_restricted.click()
time.sleep(2)

x_axis_element = driver.find_element(By.ID, "div_element")
ActionChains(driver).drag_and_drop_by_offset(x_axis_element, 500, 0).perform()
ActionChains(driver).drag_and_drop_by_offset(x_axis_element, -500, 0).perform()
time.sleep(2)

y_axis_element = driver.find_element(By.ID, "div_elementy")
ActionChains(driver).drag_and_drop_by_offset(y_axis_element, 0, 448).perform()
ActionChains(driver).drag_and_drop_by_offset(y_axis_element, 0, -206).perform()
time.sleep(2)

container_restricted = driver.find_element(By.XPATH, "//body//main//button[3]") #Container Restricted
container_restricted.click()
time.sleep(2)
container_restricted_drag = driver.find_element(By.ID, "intro")
ActionChains(driver).drag_and_drop_by_offset(container_restricted_drag, 80, 40).perform()
time.sleep(2)

driver.quit()
