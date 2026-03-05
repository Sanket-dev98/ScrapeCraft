def extract_text(soup):

    text_data = []

    paragraphs = soup.find_all("p")

    for p in paragraphs:
        text = p.get_text(strip=True)

        if text:
            text_data.append(text)

    return text_data