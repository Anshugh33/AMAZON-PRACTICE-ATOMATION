from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


driver = webdriver.Chrome()  

wait = WebDriverWait(driver, 15)

try:
   
    driver.get("https://www.amazon.com/")

    
    search_box = wait.until(EC.visibility_of_element_located((By.ID, "twotabsearchtextbox")))

    
    search_box.clear()
    search_box.send_keys("laptop")
    search_box.submit()

  
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.s-main-slot")))

    print("Laptop search results loaded.")

    search_box = wait.until(EC.visibility_of_element_located((By.ID, "twotabsearchtextbox")))
    search_box.clear()
    search_box.send_keys("bag")
    search_box.submit()

    
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.s-main-slot")))

    print("Bag search results loaded.")

finally:
    time.sleep(5)
    driver.quit()

