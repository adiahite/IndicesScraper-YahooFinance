#!/usr/bin/env python3 
#   If needed run
#       sudo apt install python3-pip
#       pip3 install requests beautifulsoup4

import requests
from bs4 import BeautifulSoup
import sys
from datetime import datetime
import os

def scraper(symbol):
    os.makedirs(".finance",exist_ok=True)
    symbol = symbol.upper().lstrip("^")
    time = datetime.now()
    timeStr = time.strftime("%Y-%m-%d_%I:%M:%S")

    # %%
    URL = "https://finance.yahoo.com/markets/world-indices/"
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/",
    }
    page = requests.get(URL,headers=headers)
    soup = BeautifulSoup(page.content,"html.parser")
    rows = soup.find_all("tr",class_="row")

    # find row that matches user inputted symbol - name, price, symbol
    for companyRow in rows:
        companySymbol = companyRow.find("span",class_="symbol").text.strip()
        if companySymbol.lstrip("^") == symbol:
            companyName = companyRow.find("td",class_="companyName").text.strip()
            prices = companyRow.find("td",attrs={"data-testid-cell": "full_day_price"}).text.strip().split()
            companyPrice = prices[0]
            finalSymbol = companySymbol.lstrip("^")
            print(companyName)

    filename = ".finance/" + finalSymbol + "_" + timeStr

    # check if file exists
    fileExisted = 0
    for file in os.listdir(".finance"):
        if file.startswith(finalSymbol + "_"):
            existingFile = open(".finance/" + file)
            fileExisted = 1
            pastDate = file.split("_")[1]
            pastTime = file.split("_")[2]
            pastPrice = existingFile.readline()
            diff = float(companyPrice.replace(",", "")) - float(pastPrice.replace(",", ""))
            print(f"Current price is {companyPrice}")
            print(f"The old price was {pastPrice}")
            if companyPrice > pastPrice:
                print(f"Company price increased by {diff} since you last checked on {pastDate} {pastTime}")
            if companyPrice < pastPrice:
                print(f"Company price decreased by {diff} since you last checked on {pastDate} {pastTime}")
            if companyPrice == pastPrice:
                print(f"Price has not changed since you last checked on {pastDate} {pastTime}")
            # delete existing file
            os.remove(".finance/" + file)
    if fileExisted == 0:
        print("Current price is " + companyPrice)
        
    # create new file
    filename = ".finance/" + finalSymbol + "_" + timeStr
    inFile = open(filename,"w")
    inFile.write(companyPrice)



if __name__ == "__main__":
    symbols = sys.argv[1:]
    for symbol in symbols:
        scraper(symbol)
        print("")