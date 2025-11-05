from selenium import webdriver

driver = webdriver.Chrome()
driver.get('https://sekai.best/card')
driver.implicitly_wait(10)
cardNum = driver.find_element(by=By.CSS_SELECTOR, value="css-1etv89n")
print(cardNum.text)
driver.quit()