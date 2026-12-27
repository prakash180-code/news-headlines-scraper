import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    page = requests.get(URL, headers=headers, timeout=10)

    if page.status_code == 200:
        soup = BeautifulSoup(page.text, "html.parser")

        items = soup.find_all("h2", attrs={"data-testid": "card-headline"})

        headlines = []
        seen = set()

        for item in items:
            headline = item.get_text(strip=True)

            if headline and headline not in seen:
                headlines.append(headline)
                seen.add(headline)

            if len(headlines) == 5:
                break

        if len(headlines) == 5:
            for i, headline in enumerate(headlines, 1):
                print(f"{i}. {headline}")
        else:
            print(f"Only {len(headlines)} unique headlines found.")

    else:
        print(f"Failed to fetch page. Status code: {page.status_code}")

except requests.exceptions.RequestException as e:
    print(f"Error fetching news: {e}")