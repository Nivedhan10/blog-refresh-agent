def evaluate_links(links):
    results = []
    for link in links:
        if any(domain in link for domain in ["healthline.com", "medicalnewstoday.com", "who.int", "gov"]):
            status = "reliable"
        else:
            status = "questionable"

        results.append({
            "url": link,
            "status": status
        })
    return results
