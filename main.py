from bs4 import BeautifulSoup, BeautifulStoneSoup
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

URL= "https://appbrewery.github.io/Zillow-Clone/"

response = requests.get(URL)
zillow_web = response.text
soup = BeautifulSoup(zillow_web, "html.parser")

#Get the price, url, and address name for each listing
prices = soup.find_all(name = "span", class_ = "PropertyCardWrapper__StyledPriceLine")
addresses = soup.find_all(name = "address")
urls = soup.find_all(name = "a", class_ = "property-card-link")

# Create arrays for each value

price_array = [price.text for price in prices]
address_array = [address.text.strip() for address in addresses]
url_array = [url['href'] for url in urls]

#Setup Selenium

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options = chrome_options)
driver.get("https://docs.google.com/forms/d/e/1FAIpQLSfvF27wQNc04qlXL8MQOT7x8BUrpJq9Xm-BtfKxXJpYhCpItA/viewform?usp=sf_link")

# Find the fields for each question

for i in range(len(price_array)):

    time.sleep(1)

    address_response = driver.find_element(By.XPATH, value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    price_response = driver.find_element(By.XPATH, value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
    url_response = driver.find_element(By.XPATH, value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')
    submit_button = driver.find_element(By.XPATH, value='//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span')

    #Fill each response field
    address_response.send_keys(address_array[i])
    price_response.send_keys(price_array[i])
    url_response.send_keys(url_array[i])

    #Click the submit button
    submit_button.click()

    another_response = driver.find_element(By.XPATH, value='/html/body/div[1]/div[2]/div[1]/div/div[4]/a')

    #If you aren't at the last property, click the another response option
    if i != len(price_array):
        another_response.click()

