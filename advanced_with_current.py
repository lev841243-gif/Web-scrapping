import requests
from bs4 import BeautifulSoup
import time

# текущие ключевые слова (из статей которые есть сейчас)
KEYWORDS = ['PostgreSQL', 'пагинац', 'ИИ', 'генератив', 'безопасност',
            'тренд', 'лидерств', 'Лего', 'стенд', 'тестов', 'лаборатор']

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept-Language': 'ru-RU,ru;q=0.9'
}

print("=" * 70)
print("ADVANCED - с текущими ключевыми словами")
print("=" * 70)

# Главная страница
response = requests.get('https://habr.com/ru/articles/', headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

articles = []
for article in soup.find_all('article')[:3]:  # Первые 3 статьи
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

    preview = article.find('div', class_='article-formatted-body')
    preview_text = preview.text.lower() if preview else ""

    articles.append({
        'title': title,
        'link': link,
        'preview': preview_text
    })

print(f"📰 Статьи для проверки:")
for article in articles:
    print(f"  • {article['title'][:50]}...")

# Проверяем полный текст
print(f"\n🔍 ПРОВЕРКА ПОЛНОГО ТЕКСТА:")
for article in articles:
    print(f"\n📖 {article['title'][:50]}...")
    print(f"🔗 {article['link']}")

    try:
        # Загружаем полную статью
        response = requests.get(article['link'], headers=headers, timeout=10)
        full_text = response.text.lower()

        # Ищем ключевые слова
        found = []
        for keyword in KEYWORDS:
            if keyword.lower() in full_text:
                found.append(keyword)

        if found:
            print(f"   ✅ В полном тексте: {', '.join(found)}")
            print(f"   📏 Размер: {len(full_text)} символов")
        else:
            print(f"   ❌ Ключевые слова не найдены")

    except Exception as e:
        print(f"   ❌ Ошибка: {e}")

    time.sleep(1)

print("\n" + "=" * 70)
print("✅ Advanced работает с текущими статьями!")
print("=" * 70)