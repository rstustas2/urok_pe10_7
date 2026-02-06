import os
import streamlit as st
from openai import OpenAI

from parse_hh import get_html, parse_resume, parse_vacancy


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
Проскорь кандидата по степени соответствия вакансии.

Сначала дай краткий аналитический комментарий.

Оцени качество резюме по шкале от 1 до 10:
- Понятность задач
- Описание решений
- Наличие результатов
- Структурированность

Затем выдай итоговую оценку соответствия вакансии (1–10).
"""


st.set_page_config(page_title="CV Scoring App", layout="centered")

st.title("📄 CV Scoring App")
st.write(
    "ИИ-ассистент для прескоринга кандидатов.\n\n"
    "Можно **вставить текст** или **ссылку на HH** ✨"
)

# --- Ввод вакансии ---
st.subheader("Описание вакансии")

vacancy_url = st.text_input("Ссылка на вакансию (HH)", key="vacancy_url")
vacancy_text = st.text_area(
    "Или вставь текст вакансии",
    height=200,
    key="vacancy_text",
)

# --- Ввод резюме ---
st.subheader("Резюме кандидата")

resume_url = st.text_input("Ссылка на резюме (HH)", key="resume_url")
resume_text = st.text_area(
    "Или вставь текст резюме",
    height=200,
    key="resume_text",
)

# --- Кнопка ---
if st.button("Оценить кандидата", key="score_button"):

    with st.spinner("Анализируем кандидата..."):

        # Вакансия
        if vacancy_url:
            html = get_html(vacancy_url)
            vacancy_data = parse_vacancy(html)
        else:
            vacancy_data = vacancy_text

        # Резюме
        if resume_url:
            html = get_html(resume_url)
            resume_data = parse_resume(html)
        else:
            resume_data = resume_text

        user_prompt = f"""
ВАКАНСИЯ:
{vacancy_data}

РЕЗЮМЕ:
{resume_data}
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0,
        )

        st.markdown("## 🧠 Результат скоринга")
        st.write(response.choices[0].message.content)

        with st.expander("📌 Используемый системный промпт"):
            st.code(SYSTEM_PROMPT)

        with st.expander("📄 Данные, отправленные в модель"):
            st.code(user_prompt)