def extract_meta(soup):

    meta_data = {}

    title = soup.title.string if soup.title else None
    meta_data["title"] = title

    description = soup.find("meta", attrs={"name": "description"})
    if description:
        meta_data["description"] = description.get("content")

    keywords = soup.find("meta", attrs={"name": "keywords"})
    if keywords:
        meta_data["keywords"] = keywords.get("content")

    return meta_data