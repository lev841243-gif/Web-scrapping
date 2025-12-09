import requests
from bs4 import BeautifulSoup

# Временные ключевые слова которые точно есть сейчас
KEYWORDS = ['ITIL', 'когнитив', 'систем', 'управлен']

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept-Language': 'ru-RU,ru;q=0.9'
}

response = requests.get('https://habr.com/ru/articles/', headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

articles = soup.find_all('article', class_='tm-articles-list__item')
if not articles:
    articles = soup.find_all('div', class_='tm-article-snippet')
if not articles:
    articles = soup.find_all('article')

print(f"Найдено статей: {len(articles)}")

for article in articles:
    title_tag = article.find('h2') or article.find('h3')
    if not title_tag:
        continue

    title = title_tag.text.strip()

    link_tag = title_tag.find('a')
    if not link_tag:
        continue

    link = link_tag['href']
    if link.startswith('/'):
        link = 'https://habr.com' + link

    time_tag = article.find('time')
    date = time_tag['title'] if time_tag and time_tag.has_attr('title') else ''

    preview = article.find('div', class_='article-formatted-body')
    preview_text = preview.text.lower() if preview else ""

    # Проверяем ключевые слова
    if any(keyword.lower() in preview_text for keyword in KEYWORDS):
        print(f'{date} – {title} – {link}')