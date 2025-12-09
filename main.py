import requests
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

# Чтобы Habr думал что это браузер
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept-Language': 'ru-RU,ru;q=0.9'
}

response = requests.get('https://habr.com/ru/articles/', headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, 'html.parser')


#  Ищем статьи по классам
articles = soup.find_all('article', class_='tm-articles-list__item')

#  Если не нашли
if not articles:
    articles = soup.find_all('div', class_='tm-article-snippet')
if not articles:
    articles = soup.find_all('article')  # последний вариант

print(f"Найдено статей: {len(articles)}")

for article in articles:
    # Ищем заголовок
    title_tag = article.find('h2') or article.find('h3') or article.find('a', class_='tm-title__link')
    if not title_tag:
        continue

    title = title_tag.text.strip()

    # Ищем ссылку
    link_tag = title_tag.find('a') if title_tag.name != 'a' else title_tag
    if not link_tag or 'href' not in link_tag.attrs:
        continue

    link = link_tag['href']
    if link.startswith('/'):
        link = 'https://habr.com' + link

    # Ищем дату
    time_tag = article.find('time')
    date = time_tag['title'] if time_tag and time_tag.has_attr('title') else ''
    if not date and time_tag:
        date = time_tag.text.strip()

    # Ищем текст статьи
    preview = article.find('div', class_='article-formatted-body')
    if not preview:
        # Пробуем новый класс
        preview = article.find('div', class_='tm-article-body')
    if not preview:
        preview = article

    preview_text = preview.text.lower()

    # Проверяем ключевые слова
    if any(keyword in preview_text for keyword in KEYWORDS):
        print(f'{date} – {title} – {link}')