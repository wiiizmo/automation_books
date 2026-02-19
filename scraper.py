import requests
from bs4 import BeautifulSoup
import csv

url = "https://quotes.toscrape.com/"


response = requests.get(url)
print(response.status_code)

soup = BeautifulSoup(response.text, "html.parser")
quotes = soup.find_all("span", attrs={"class":"text"})
authors = soup.find_all("small", attrs={"class":"author"})

file = open("scraped_quotes.csv", "w")
writer = csv.writer(file)

writer.writerow(["QUOTES", "AUTHORS"])

for quote, author in zip(quotes, authors):
    #print(f"{quote.text} \n- {author.text}")
    writer.writerow([quote.text, author.text])

file.close()
