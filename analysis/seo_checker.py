def check_seo(meta, images):

    report = {}

    # ----- Title Check -----
    title = meta.get("title")

    if title:
        title_length = len(title)

        report["title_present"] = True
        report["title_length"] = title_length

        if 50 <= title_length <= 60:
            report["title_status"] = "good"
        else:
            report["title_status"] = "not optimal"
    else:
        report["title_present"] = False
        report["title_length"] = 0
        report["title_status"] = "missing"


    # ----- Meta Description Check -----
    description = meta.get("description")

    if description:
        desc_length = len(description)

        report["description_present"] = True
        report["description_length"] = desc_length

        if 150 <= desc_length <= 160:
            report["description_status"] = "good"
        else:
            report["description_status"] = "not optimal"
    else:
        report["description_present"] = False
        report["description_length"] = 0
        report["description_status"] = "missing"


    # ----- Image ALT Check -----
    missing_alt = 0

    for img in images:
        if not img.get("alt"):
            missing_alt += 1

    report["images_missing_alt"] = missing_alt

    return report