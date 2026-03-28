from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs


def parse_homepage(html):
    soup = BeautifulSoup(html, "html.parser")
    websites = soup.find_all("dd", "websites")
    if websites and len(websites) > 0:
        websites = websites[0]
        sites = websites.find_all("li")
        if sites and len(sites) > 0:
            result = {}
            for site in sites:
                site_name = site.text.strip()
                original = site.a.get("href")
                url_parse = urlparse(original).query
                query_parse = parse_qs(url_parse)
                if "url" in query_parse:
                    result[site_name] = query_parse["url"]
            return result
    return None
