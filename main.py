from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import wait
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

get_property={
    "price":[],
    "link":[],
    "address":[]
}

zillow_url="https://appbrewery.github.io/Zillow-Clone/"
form_url="https://docs.google.com/forms/d/e/1FAIpQLSfksFOKDP_Jt94JdyfxEc6lVpLfV0XnJYFvuHVMpsXuazcrcA/viewform?usp=dialog"

response=requests.get(url=zillow_url)
response.raise_for_status()


soup=BeautifulSoup(response.text,"lxml")

item_list=soup.find_all("div",class_="StyledCard-c11n-8-84")

for items in item_list:
    get_property["address"].append(items.find("address").text.strip())
    get_property["link"].append(items.find("a", class_="StyledPropertyCardDataArea-anchor").get("href").strip())
    get_property["price"].append(items.find("span", class_="PropertyCardWrapper__StyledPriceLine").text.split(" ")[0].split("/")[0])


chrome_options=webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options=chrome_options)
driver.get(form_url)

wait=WebDriverWait(driver,60)

def fill_address(address):
    if not address:
        raise ValueError("The response was Empty")
    address_fill = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input'
        ))
    )


    address_fill.click()
    address_fill.clear()
    address_fill.send_keys(address)


def fill_price(price):
    if not price:
        raise ValueError("The response was Empty")
    price_fill=wait.until(
        EC.element_to_be_clickable((By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input'))
    )

    price_fill.click()
    price_fill.clear()
    price_fill.send_keys(price)

def fill_link(link):
    if not link:
        raise ValueError("The response was Empty")
    link_fill=wait.until(
        EC.element_to_be_clickable((By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input'))
    )
    link_fill.click()
    link_fill.clear()
    link_fill.send_keys(link)


def submit():
    submit_button=wait.until(
        EC.element_to_be_clickable((By.XPATH,'//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span'))
    )
    submit_button.click()

def new_response():
    new_res=wait.until(
        EC.element_to_be_clickable((By.LINK_TEXT,'Submit another response'))
    )
    new_res.click()

for n in range(len(get_property["price"])):
    fill_address(get_property["address"][n])
    fill_price(get_property["price"][n])
    fill_link(get_property["link"][n])
    submit()
    new_response()

driver.quit()