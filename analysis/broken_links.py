import requests


def check_broken_links(links):

    broken_links = []

    for link in links:

        try:
            response = requests.head(link, timeout=5)

            if response.status_code >= 400:
                broken_links.append(link)

        except requests.RequestException:
            broken_links.append(link)

    return broken_links