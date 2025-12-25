
def click_headline(page):
  headline = page.query_selector("a.flex.ml-3.items-center[href^='/latest-crypto-news']")
  return headline.get_attribute("href").strip()