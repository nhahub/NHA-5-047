from selenium import webdriver
from selenium.webdriver.chrome.service import Service 
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import requests
import lxml
from bs4 import BeautifulSoup
import time
import csv

link = 'https://www.jumia.com.eg/smartphones/#catalog-listing'

product_data = []
def jumia(link):
    for i in range(10):
        if i == 0:
                link = link
        else:
               link = f'https://www.jumia.com.eg/smartphones/#catalog-listing?page={i+1}'
        try:
                service = Service(ChromeDriverManager().install())
                browser = webdriver.Chrome(service=service)
                browser.get(link)
                time.sleep(5)

                product_list = browser.find_elements('div', {'class name': 'info'})
                
                for product in product_list:
                        html_code = product.get_attribute('outerHTML')
                        soup = BeautifulSoup(html_code,'html.parser')
                        try:
                                product_name = product.find('h3', {'class': 'name'}).text
                        except:
                                product_name = 'N/A'
                        try:
                                product_old_price = product.find('div', {'class': 'prc'}).text
                        except:
                                product_old_price = 'N/A'
                        try:
                                product_new_price = product.find('div', {'class': 'old'}).text
                        except:
                                product_new_price = 'N/A'
                        try:
                                product_discount = product.find('div', {'class': 'bdg _dsct _sm'}).text
                        except:
                                product_discount = 'N/A'
                        try:
                                product_rating = product.find('div', {'class': 'stars _s'}).text
                        except:
                                product_rating = 'N/A'
                        try:
                                product_link = product.find('a', {'class': 'core'}).get('href')
                        except:
                                product_link = 'N/A'

                print(f"Product Name: {product_name}")
                print(f"Product Old Price: {product_old_price}")
                print(f"Product New Price: {product_new_price}")
                print(f"Product Discount: {product_discount}")
                print(f"Product Rating: {product_rating}")
                # print(f"Product Reviews: {product_reviews}")
                print(f"Product Link: {product_link}")
                print("--------------------------------------------------")
        except Exception as e:
                print(f"something went wrong with: {e}")

jumia(link)


