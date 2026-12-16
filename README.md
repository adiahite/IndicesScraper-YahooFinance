# Yahoo Finance World Indices Scraper

A command-line Python utility that fetches financial data for one or more stock ticker symbols and saves the results locally.

## Objectives
* Write Python scripts 
* Use Python constructs
* Scrape the static website that does not require authentication using **request** and **BeautifulSoup** libraries

## Resources & Credits
* An assignment designed by Prof. Ekaterina Miller at North Idaho College
* [Beautiful Soup: Build a Web Scraper With Python](https://realpython.com/beautiful-soup-web-scraper-python/ )


## Program Details
` ./stock {stockSymbol} `

- [ ] Creates a `.finance` directory
- [ ] accesses [https://finance.yahoo.com/markets/world-indices/](https://finance.yahoo.com/markets/world-indices/) and finds the information for each ` stock symbol ` the user entered in the command line
- [ ] Full stock name and current stock price are printed in the console. A file is created, containing the stock price. File name specifies stock symbol and date searched.
- [ ] If the file exists, the old and current stock price are printed to the console and the increase/decrease is noted.
   - [ ] The file containing the old stock price is then replaced



## Example Run
```bash
$ ./stock ^xde XDB ^FTSE GSPC
Euro Currency Index
Current price is 107.43

British Pound Currency Index
Current price is 128.49

FTSE 100
Current price is 10,744.73

S&P 500
Current price is 6,984.58
The old price was 6,984.58
Price has not changed since you last checked on 2026-12-15 01:30:59
```
