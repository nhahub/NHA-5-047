# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service 
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.common.by import By
import requests
import lxml
from bs4 import BeautifulSoup
import time
import csv


link = "https://www.amazon.eg/s?i=electronics&rh=n%3A21832883031&s=popularity-rank&fs=true&language=en&ref=lp_21832883031_sar"

product_data = []
def amazon(link):
    try:
        for i in range(11):
            if i == 0:
                link = link
            else:
                link = f'https://www.amazon.eg/s?i=electronics&rh=n%3A21832883031&s=popularity-rank&fs=true&language=en&ref=lp_21832883031_sar&page={i+1}'
            page = requests.get(link)
            src = page.content
            soup = BeautifulSoup(src, 'html.parser')
            # print(soup.prettify())
            product_list = soup.find_all('div', {'class': 'a-section a-spacing-small puis-padding-left-small puis-padding-right-small'})
            # print(product_list)
            try:
                for prodct in product_list:
                    try:
                        product_name = prodct.find('h2', {'class': 'a-size-base-plus'}).text
                    except:
                        product_name = 'N/A'
                    try:
                        product_price = prodct.find('span', {'class': 'a-price-whole'}).text
                    except:
                        product_price = 'N/A'
                    try:
                        product_rating = prodct.find('div', {'class': 'a-row a-size-small'}).find('span', {'aria-hidden': 'true'}).text
                    except: 
                        product_rating = 'N/A'
                    try:
                        product_reviews = prodct.find('span', {'class': 'a-size-mini puis-normal-weight-text s-underline-text'}).text
                    except:
                        product_reviews = 'N/A'
                    try:
                        product_link = prodct.find('a', {'class': 'a-link-normal s-line-clamp-4 s-link-style a-text-normal'}).get('href')
                    except:
                        product_link = 'N/A'
                    try:
                        product_discount = prodct.find('div', {'class': 'a-row a-size-base a-color-secondary'}).find('span').text
                    except:
                        product_discount = 'No featured offers available'
                        
                    if product_price == 'N/A':
                        product_price = prodct.find('div', {'class': 'a-row a-size-base a-color-secondary'}).find('span',{'class':'a-color-base'}).text
                        
                    # print(f"Product Name: {product_name}")
                    # print(f"Product Price: {product_price}")
                    # print(f"Product Discount: {product_discount}")
                    # print(f"Product Rating: {product_rating}")
                    # print(f"Product Reviews: {product_reviews}")
                    # print(f"Product Link: {product_link}")
                    # print("--------------------------------------------------")
                    
                    product_data.append({
                        'Product Name': product_name,
                        'Product Price': product_price,
                        'Product Discount': product_discount,
                        'Product Rating': product_rating,
                        'Product Reviews': product_reviews,
                        'Product Link': product_link
                        })
            except Exception as e:
                continue
                
            print(f"Total Products Scraped: {len(product_data)}")
    except Exception as e:
        print(f"something went wrong with: {e}")
        
# def printing_file():
#      path = r"D:\Mavis\Omar Adel\DEPI\Web Scraping\amazon_products.csv"
#      keys = product_data[0].keys()
#      with open(path, 'w', newline='', encoding='UTF-8') as output_file:
#          dict_writer = csv.DictWriter(output_file, keys)
#          dict_writer.writeheader()
#          dict_writer.writerows(product_data)
#      print(f"Data has been written successfully")

amazon(link)
# printing_file()
