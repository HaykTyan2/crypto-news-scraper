from playwright.sync_api import sync_playwright

_playwright = None
_browser = None
_context = None

def start_browser():
  global _playwright, _browser, _context
  _playwright = sync_playwright().start()
  _browser = _playwright.chromium.launch(headless=True)
  _context = _browser.new_context(
    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
              "AppleWebKit/537.36 (KHTML, like Gecko) "
              "Chrome/118.0.0.0 Safari/537.36"
  )

def stop_browser():
  global _playwright, _browser, _context
  if _context:
    _context.close()
  if _browser:
    _browser.close()
  if _playwright:
    _playwright.stop()

def new_page(url):
  global _playwright, _browser, _context
  page = _context.new_page()
  page.goto(url, wait_until="domcontentloaded")
  return page


