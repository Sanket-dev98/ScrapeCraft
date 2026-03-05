def extract_tables(soup):

    tables_data = []

    tables = soup.find_all("table")

    for table in tables:
        rows = []

        for tr in table.find_all("tr"):
            cols = [td.get_text(strip=True) for td in tr.find_all(["td", "th"])]

            if cols:
                rows.append(cols)

        tables_data.append(rows)

    return tables_data