def calculate_score(keyword, content):
    keyword = keyword.lower()
    title = content.title.lower()
    body = content.body.lower()

    if keyword in title:
        if keyword == title:
            return 100
        return 70

    if keyword in body:
        return 40

    return 0