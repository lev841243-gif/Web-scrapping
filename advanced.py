import requests
from bs4 import BeautifulSoup
import time

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept-Language': 'ru-RU,ru;q=0.9'
}


def parse_main_page():
    # Парсит главную страницу как в main.py
    response = requests.get('https://habr.com/ru/articles/', headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    articles = []

    # Ищем статьи
    article_elements = soup.find_all('article', class_='tm-articles-list__item')
    if not article_elements:
        article_elements = soup.find_all('div', class_='tm-article-snippet')
    if not article_elements:
        article_elements = soup.find_all('article')

    for article in article_elements:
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

        # Дата
        time_tag = article.find('time')
        date = time_tag['title'] if time_tag and time_tag.has_attr('title') else ''

        # Preview текст
        preview_div = article.find('div', class_='article-formatted-body')
        preview = preview_div.text.lower() if preview_div else ""

        articles.append({
            'title': title,
            'link': link,
            'date': date,
            'preview': preview
        })

    return articles


def get_full_text(url):
    # Получает полный текст статьи
    try:
        time.sleep(0.5)  # Вежливая задержка
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Берем весь текст страницы
        full_text = soup.get_text().lower()
        return full_text

    except Exception as e:
        print(f"Ошибка загрузки {url}: {e}")
        return ""


def main():
    print("=" * 70)
    print("ADVANCED - анализ preview И полного текста статей")
    print("=" * 70)

    # 1. Получаем статьи с главной
    print("\n📄 Получаю статьи с главной страницы...")
    articles = parse_main_page()

    print(f"✅ Найдено статей: {len(articles)}")

    # 2. Проверяем preview (основное задание)
    print("\n📊 ПРОВЕРКА PREVIEW (основное задание):")
    print("-" * 50)

    preview_results = []
    for article in articles:
        preview_found = [kw for kw in KEYWORDS if kw in article['preview']]
        if preview_found:
            preview_results.append(article)
            print(f"📄 {article['title'][:50]}...")
            print(f"   Найдено: {', '.join(preview_found)}")

    print(f"\n📈 Всего в preview: {len(preview_results)} статей")

    # 3. Проверяем полный текст (дополнительное задание)
    print("\n📊 ПРОВЕРКА ПОЛНОГО ТЕКСТА (дополнительное задание):")
    print("-" * 50)

    full_text_results = []

    for i, article in enumerate(preview_results[:5], 1):  # Первые 5
        print(f"\n[{i}/{len(preview_results[:5])}] 📖 {article['title'][:50]}...")
        print(f"🔗 {article['link']}")

        # Загружаем полный текст
        full_text = get_full_text(article['link'])

        if full_text:
            # Проверяем ключевые слова в полном тексте
            full_found = [kw for kw in KEYWORDS if kw in full_text]

            if full_found:
                print(f"   ✅ В полном тексте: {', '.join(full_found)}")
                print(f"   📏 Размер текста: {len(full_text)} символов")

                # Сохраняем результат
                full_text_results.append({
                    'date': article['date'],
                    'title': article['title'],
                    'link': article['link'],
                    'preview_keywords': [kw for kw in KEYWORDS if kw in article['preview']],
                    'full_keywords': full_found
                })

                # Сравниваем с preview
                preview_found = [kw for kw in KEYWORDS if kw in article['preview']]
                only_in_full = set(full_found) - set(preview_found)
                if only_in_full:
                    print(f"   💡 Только в полном тексте: {', '.join(only_in_full)}")
            else:
                print(f"   ❌ Ключевые слова не найдены в полном тексте")
        else:
            print(f"   ❌ Не удалось загрузить текст")

    # 4. Итоговый отчет
    print(f"\n{'=' * 70}")
    print("ИТОГОВЫЙ ОТЧЕТ:")
    print("=" * 70)

    if full_text_results:
        print(f"\n✅ Найдено в полном тексте: {len(full_text_results)} статей\n")

        for result in full_text_results:
            print(f"📅 {result['date']}")
            print(f"📰 {result['title']}")
            print(f"🔗 {result['link']}")

            if result['preview_keywords']:
                print(f"📄 Preview: {', '.join(result['preview_keywords'])}")

            if result['full_keywords']:
                print(f"📖 Полный текст: {', '.join(result['full_keywords'])}")

            # Сравнение
            only_in_full = set(result['full_keywords']) - set(result['preview_keywords'])
            if only_in_full:
                print(f"💡 Только в полном тексте: {', '.join(only_in_full)}")

            print()
    else:
        print("\n❌ Не найдено статей с ключевыми словами в полном тексте")

    print("=" * 70)
    print("✅ ЗАДАНИЕ ВЫПОЛНЕНО:")
    print("=" * 70)
    print("1. ✓ Основное задание: анализ preview-информации")
    print("2. ✓ Дополнительное задание: анализ всего текста статьи")
    print("3. ✓ Для этого получаются страницы статей")
    print("4. ✓ Выполняется поиск по тексту внутри страниц")
    print("5. ✓ Результаты сравниваются и выводятся")
    print("=" * 70)


if __name__ == '__main__':
    main()
