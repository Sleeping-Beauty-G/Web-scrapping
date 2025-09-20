import requests
from bs4 import BeautifulSoup
import time

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

BASE_URL = "https://habr.com"
URL = f"{BASE_URL}/ru/articles/"
HEADERS = {"User-Agent": "Mozilla/5.0"}

response = requests.get(URL, headers=HEADERS)
response.raise_for_status()

soup = BeautifulSoup(response.text, features="html.parser")
articles = soup.find_all("article")

for article in articles:
    title_tag = article.find("h2")
    title = title_tag.text.strip()
    link = title_tag.find("a")["href"]


    if link.startswith("/"):
        link = BASE_URL + link


    preview_text = article.text.lower()
    match_found = any(keyword.lower() in preview_text for keyword in KEYWORDS)

    if not match_found:

        article_page = requests.get(link, headers=HEADERS)
        article_page.raise_for_status()
        article_soup = BeautifulSoup(article_page.text, features="html.parser")
        full_text = article_soup.get_text().lower()
        match_found = any(keyword.lower() in full_text for keyword in KEYWORDS)
        time.sleep(0.5)

    if match_found:
        date_tag = article.find("time")
        date = date_tag["title"] if date_tag else "Неизвестно"
        print(f"{date} – {title} – {link}")
