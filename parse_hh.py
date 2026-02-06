import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
}


def get_html(url: str) -> str:
    """Загружает HTML страницы HH"""
    response = requests.get(url, headers=HEADERS, timeout=10)
    response.raise_for_status()
    return response.text


def parse_resume(html: str) -> str:
    """Парсит резюме HH и возвращает markdown-текст"""
    soup = BeautifulSoup(html, "html.parser")

    blocks = []

    name = soup.find("h2")
    if name:
        blocks.append(f"# {name.text.strip()}")

    experience = soup.get_text(separator="\n")
    blocks.append("## Резюме кандидата\n")
    blocks.append(experience[:8000])  # ограничиваем размер

    return "\n\n".join(blocks)


def parse_vacancy(html: str) -> str:
    """Парсит вакансию HH и возвращает markdown-текст"""
    soup = BeautifulSoup(html, "html.parser")

    title = soup.find("h1")
    description = soup.get_text(separator="\n")

    blocks = []
    if title:
        blocks.append(f"# {title.text.strip()}")

    blocks.append("## Описание вакансии\n")
    blocks.append(description[:8000])

    return "\n\n".join(blocks)