def extract_links(soup):

    links = []

    a_tag = soup.find_all("a")

    for a in a_tag:
        href = a.get("href")

    if href:
        links.append(href)

    return links