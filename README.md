# CV Scoring App (Урок PE10.7)

Streamlit-приложение для прескоринга кандидатов на вакансии с использованием LLM.

## Возможности
- Ручной ввод текста вакансии и резюме
- Вставка ссылок на hh.ru
- Автоматический парсинг вакансий и резюме
- AI-оценка соответствия кандидата вакансии

## Стек
- Python
- Streamlit
- OpenAI API
- Requests
- BeautifulSoup

## Запуск локально
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py

Примечания

Для корректной работы парсинга hh.ru используется заголовок User-Agent.
