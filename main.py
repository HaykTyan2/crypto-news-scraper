from src.browser import start_browser, stop_browser, new_page
from src.headline import click_headline
from src.news_scraper import scrape_news
from src.csvwriter import write_csv 
BASE_URL = "https://www.coindesk.com/"

def main():
  #STEP 1: STARTING BROWSER, RETRIEVING HEADLINE
  start_browser()
  page = new_page(BASE_URL)
  headline = click_headline(page)
  
  #STEP 2: GOING INTO THE HEADLINE
  headlineURL = BASE_URL + headline
  page = new_page(headlineURL)

  #STEP 3: RETURNING HEADLINES
  print("LATEST HEADLINE NEWS...\n")
  headline, hrefList = scrape_news(page)
  write_csv(headline, hrefList)

  stop_browser()
  
if __name__ == "__main__":
  main()

