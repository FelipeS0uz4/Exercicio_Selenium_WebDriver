from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://localhost:5500/index.html")
time.sleep(0.8)
driver.find_element(By.ID, "nome").send_keys("Felipe Souza Panichi")
time.sleep(0.8)
driver.find_element(By.ID, "ra").send_keys("123456789")
time.sleep(0.8)
driver.find_element(By.ID, "nascimento").send_keys("28-07-2004")
time.sleep(0.8)
driver.find_element(By.ID, "ADS").click()
time.sleep(0.8)
slider = driver.find_element(By.ID, "aproveitamento")
driver.execute_script("""
    arguments[0].value = 7;
    arguments[0].dispatchEvent(new Event('input'));
""", slider)
time.sleep(0.8)
driver.find_element(By.ID, "opniao").send_keys("Talvez a aula seria muito mais valia se caso fossem feitas em sala de aula presencial")
time.sleep(0.8)
driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
driver.quit()