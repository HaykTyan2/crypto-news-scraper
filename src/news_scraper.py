

def scrape_news(page):  
  # date = page.query_selector("div.font-metadata.text-color-charcoal-600 span.flex self-center ml-2").inner_text().strip()
  mainList = []
  hrefList = []
  container = page.query_selector_all("div.bg-white.flex.gap-6.w-full.shrink.justify-between")
  for cont in container:
    secList = []
    parent = cont.query_selector_all("div.flex.flex-col")
    for par in parent:
      children = par.query_selector_all("p, a")
      for x in children:
        if "text-color-charcoal-900" in x.get_attribute("class") and x.get_attribute("href"):
          href = x.get_attribute("href").strip()
          hrefList.append(href)
        text = x.inner_text().strip()
        if text not in secList:
          secList.append(text)
    mainList.append(secList)

  return mainList, hrefList

  


  