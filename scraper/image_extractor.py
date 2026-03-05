def extract_images(soup):

    # create a list
    images = []

    img_tag = soup.find_all("img")

    for img in img_tag:
        src = img.get("src")

    if src:
        images.append(src)

    return images