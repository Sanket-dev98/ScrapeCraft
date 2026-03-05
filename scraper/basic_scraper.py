import requests

from parser import parse_html
from link_extractor import extract_links
from image_extractor import extract_images
from meta_extractor import extract_meta
from text_extractor import extract_text
from table_extractor import extract_tables

def scrape_website(url):

    # fetch webpage
    response = requests.get(url)

    # parse html
    soup = parse_html(response.text)

    # call extractors
    links = extract_links(soup)
    images = extract_images(soup)
    meta = extract_meta(soup)
    text = extract_text(soup)
    tables = extract_tables(soup)

    # combine results
    result = {
        "url": url,
        "meta": meta,
        "links": links,
        "images": images,
        "text": text,
        "tables": tables
    }

    return result

if __name__ == "__main__":

    url = "https://stackoverflow.com/questions"

    data = scrape_website(url)

    print(data)