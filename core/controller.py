from scraper.basic_scraper import scrape_website
from analysis.seo_checker import check_seo
from analysis.keyword_analysis import analyze_keywords
from analysis.broken_links import check_broken_links

from automation.selenium_bot import SeleniumBot


def process_url(url):

    result = {}

    # -------- SCRAPER --------
    data = scrape_website(url)

    result["scraper_data"] = data

    # -------- ANALYSIS --------
    seo = check_seo(data["meta"], data["images"])
    keywords = analyze_keywords(data["text"])
    broken = check_broken_links(data["links"])

    result["analysis"] = {
        "seo": seo,
        "keywords": keywords,
        "broken_links": broken
    }

    # -------- AUTOMATION --------
    bot = SeleniumBot()

    bot.open(url)

    screenshot_path = bot.screenshot()

    bot.close()

    result["automation"] = {
        "screenshot": screenshot_path
    }

    return result