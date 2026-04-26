from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch browser
driver = webdriver.Chrome()

# Open file
driver.get('file:///C:/Users/Satwik%20Harpale/Desktop/devops_set_1/Q5/index.html')

# Click button
button = driver.find_element(By.TAG_NAME, "button")
button.click()

time.sleep(2)

# Get output text
output = driver.find_element(By.ID, "output").text

print("Output:", output)

# Validate result
if output == "Hello Student!":
    print("Test Passed")
else:
    print("Test Failed")

driver.quit()