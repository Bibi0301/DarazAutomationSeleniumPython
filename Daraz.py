from selenium import webdriver
from selenium.webdriver.chrome.service import Service #Specifies ChromeDriver path & manages its process
from selenium.webdriver.chrome.options import Options #Options is used to customize the Chrome browser behavior before launching it.
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait #wait import gareko
from selenium.webdriver.support import expected_conditions as EC #yo bhaneko explicit wait

chrome_options=Options()
chrome_options.add_argument("--start-maximized")

#location of chromedrive
service = Service(r'C:\Users\Asus\Downloads\chromedriver-win64 (1)\chromedriver-win64\chromedriver.exe');


#initialize the driver
driver=webdriver.Chrome(service=service, options=chrome_options) #use garna ko lagi bhitra lekheko lekhni

#open sanitize email
driver.get("https://www.daraz.com.np/#?")

#wait initialize garni
wait=WebDriverWait(driver, 10)

login = wait.until(
    EC.visibility_of_element_located((By.XPATH, "//a[normalize-space()='Login']"))
).click()


username=wait.until(
    EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Please enter your Phone or Email']"))
).send_keys("abc.com")

pw=wait.until(
    EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Please enter your password']"))
).send_keys("abcd*88")

#orget_pw=driver.find_element(By.XPATH, "//div[text()='Forgot password?']").click()
time.sleep(10)
button = driver.find_element(By.XPATH, "//button[text()='LOGIN']").click()
#no acc signup
#new_acc=driver.find_element(By.XPATH, "//span[text()='Sign up']").click()

#continue with google
#google=driver.find_element(By.XPATH, "//span[normalize-space()='Google']").click()

#close broswer
driver.quit()