from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Initialize Chrome WebDriver
driver = webdriver.Chrome()
driver.maximize_window()

# Implicit wait (global)
driver.implicitly_wait(5)

driver.get("https://www.amazon.com")

# Optional: handle popups (region or sign-in overlays)
try:
    driver.find_element(By.ID, "nav-main")
except:
    pass

# Explicit wait for search box (SINGLE element, not a list!)
wait = WebDriverWait(driver, 10)
search_box = wait.until(
    EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
)

# Type "laptop" and submit
search_box.send_keys("laptop")
search_box.submit()

# Explicit wait for search results (LIST of results is OK here)
results = wait.until(
    EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "div.s-main-slot div[data-component-type='s-search-result']")
    )
)

# Get the title of the first search result
first_result = results[0]   # pick the first item from the list
title = first_result.find_element(By.TAG_NAME, "h2").text
print("First Search Result Title:", title)

# Validate that "laptop" is in the title (case-insensitive)
assert "laptop" in title.lower()
print("Validation passed : 'laptop' found in first search result.")

# Close browser
driver.quit()
