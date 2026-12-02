from selenium import webdriver
from selenium.webdriver.chrome.service import Service 
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import time
import csv

link = 'https://www.noon.com/egypt-en/electronics-and-mobiles/mobiles-and-accessories/mobiles-20905/'
product_data = []

def noon(link):
    for i in range(10):
          if i == 0:
               link = link
          else:
               link = f'https://www.noon.com/egypt-en/electronics-and-mobiles/mobiles-and-accessories/mobiles-20905/?page={i+1}'
          try:
               service = Service(ChromeDriverManager().install())
               browser = webdriver.Chrome(service=service)
               browser.get(link)
               time.sleep(5)

               product_list = browser.find_elements('class name','_wrapper_i1yaq_1')
               counter = 1
               for product in product_list:
                    html_code = product.get_attribute('outerHTML')
                    soup = BeautifulSoup(html_code,'html.parser')
                    try:
                         product_name = soup.find('h2', {'class': '_title_i1yaq_19'}).text
                    except:
                         product_name = 'N/A'
                    try:
                         product_price = soup.find('strong', {'class': '_amount_1o2w0_59'}).text
                    except:
                         product_price = 'N/A'
                    try:
                         product_discount = soup.find('span', {'class': '_discountText_17riy_47'}).text
                    except:
                         product_discount = 'N/A'
                    try:
                         product_rating = soup.find('div', {'class': '_textCtr_1r83y_16'}).text
                    except:
                         product_rating = 'N/A'
                    try:
                         product_reviews = soup.find('div', {'class':'_countCtr_1r83y_47'}).find('span').text
                    except:
                         product_reviews = 'N/A'

                    # print(f"Product Name: {product_name}")
                    # print(f"Product Price: {product_price}")
                    # print(f"Product Discount: {product_discount}")
                    # print(f"Product Rating: {product_rating}")
                    # print(f"Product Reviews: {product_reviews}")
                    # print("--------------------------------------------------")

                    product_data.append({
                    'Product Name': product_name,
                    'Product Price': product_price,
                    'Product Discount': product_discount,
                    'Product Rating': product_rating,
                    'Product Reviews': product_reviews,
                    })
               print(f"Total Products Scraped: {len(product_data)}")
          except Exception as e:
               print(f"something went wrong with: {e}")

def printing_file():
     path = r"D:\Mavis\Omar Adel\DEPI\Web Scraping\noon_products final.csv"
     keys = product_data[0].keys()
     with open(path, 'w', newline='', encoding='UTF-8') as output_file:
         dict_writer = csv.DictWriter(output_file, keys)
         dict_writer.writeheader()
         dict_writer.writerows(product_data)
     print(f"Data has been written successfully")



noon(link)
# print(product_data)
printing_file()

