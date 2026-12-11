import spacy
from spacy.matcher import Matcher

model = spacy.load("uk_core_news_sm")

rule = model.add_pipe("entity_ruler", before="ner")

# patterns = [
#     {"label": "LANGUAGE",
#      "pattern": "Python"}
# ]
#
# rule.add_patterns(patterns)
# text_2 = """
# Python (найчастіше вживане прочитання — «Па́йтон», запозичено назву[5] з британського шоу Монті Пайтон) — інтерпретована об'єктно-орієнтована мова програмування високого рівня із суворою динамічною типізацією[6]. Розроблена на початку 1990-х років Гвідо ван Россумом. Структури даних високого рівня разом із динамічною семантикою та динамічним зв'язуванням роблять її привабливою для швидкої розробки програм, а також як засіб поєднування наявних компонентів. Python підтримує модулі та пакети модулів, що сприяє модульності та повторному використанню коду. Інтерпретатор Python та стандартні бібліотеки доступні як у скомпільованій, так і у вихідній формі на всіх основних платформах. В мові програмування Python підтримується кілька парадигм програмування, зокрема: об'єктно-орієнтована, процедурна, аспектно-орієнтована та функціональна.
# """
#
# final_doc = model(text_2)
#
# for i in final_doc.ents:
#     print(i.text, i.label_)
#
# text = """
# Microsoft Corporation (укр. Майкрософт Корпорейшн, Корпорація Майкрософт) — багатонаціональна з американським корінням корпорація комп'ютерних технологій зі 124 тис. працівників у 102 країнах (2017 р.), є найбільшою у світі компанією-виробником програмного забезпечення. Головний офіс розташований у корпоративному кампусі в Редмонді (Вашингтон, США).
#
#
# Штаб-квартира Майкрософт у Аргентині
# Найпопулярнішими продуктами корпорації є операційні системи Microsoft Windows та офісний пакет Microsoft Office. Microsoft володіє значними компаніями в інших частинах ринку, як от кабельна телевізійна мережа MSNBC, інтернет-портал MSN і мультимедійна енциклопедія Microsoft «Encarta». Компанія також продає апаратне забезпечення, наприклад, комп'ютерні миші Microsoft, а також такі розважальні продукти, як Xbox, Xbox 360, Xbox One, Xbox Series X/S та MSN TV.
#
# Назва «Microsoft» означає програми для мікрокомп'ютерів, що зараз часто зменшують до двох літер — МС (або англ. MS).
#
# """
#
# matcher = Matcher(model.vocab)
#
# new_vocab = [
#     {"LOWER": {"IN": ["python", "пайтон", "Па́йтон"]}}
# ]
#
# """
# TEXT - точний текст
# POS -
# IS_DIGIT
# LIKE_EMAIL
# LIKE_URL
#
# """
# matcher.add("LANGUAGE", [new_vocab])
#
# text_to_model = model(text_2)
#
# text_after_matcher = matcher(text_to_model)
#
# print("___________________________________________")
#
# for i, start, end in text_after_matcher:
#     print(text_to_model[start:end].text)
#
# """
#
# PER - Людина
# LOC - локація , об'єкт , місце
# ORG -  організація
# MISC - інші сутності
#
# """











patterns = [
    {"label": "LANGUAGE", "pattern": [{"LOWER": "python"}]},
    {"label": "LANGUAGE", "pattern": [{"LOWER": "sql"}]},
    {"label": "LANGUAGE", "pattern": [{"LOWER": "c#"}]},
    {"label": "LANGUAGE", "pattern": [{"LOWER": "javascript"}]},
    {"label": "TECHNOLOGY", "pattern": [{"LOWER": "docker"}]},
    {"label": "TECHNOLOGY", "pattern": [{"LOWER": "rest"}, {"LOWER": "api"}]},
    {"label": "TECHNOLOGY", "pattern": [{"LOWER": "ci/cd"}]},
    {"label": "TOOL", "pattern": [{"LOWER": "git"}]},
    {"label": "TOOL", "pattern": [{"LOWER": "github"}]},
    {"label": "TOOL", "pattern": [{"LOWER": "postman"}]},
    {"label": "TOOL", "pattern": [{"LOWER": "vs"}, {"LOWER": "code"}]},
    {"label": "DATABASE", "pattern": [{"LOWER": "postgresql"}]},
    {"label": "DATABASE", "pattern": [{"LOWER": "redis"}]},
    {"label": "DATABASE", "pattern": [{"LOWER": "sqlite"}]},
    {"label": "FRAMEWORK", "pattern": [{"LOWER": "django"}]},
    {"label": "FRAMEWORK", "pattern": [{"LOWER": "fastapi"}]},
    {"label": "FRAMEWORK", "pattern": [{"LOWER": "react"}]},
    {"label": "ROLE", "pattern": [{"LOWER": "backend-розробник"}]},
    {"label": "ROLE", "pattern": [{"LOWER": "fullstack-розробник"}]},
    {"label": "ROLE", "pattern": [{"LOWER": "qa"}, {"LOWER": "інженер"}]},
    {"label": "SOFT_SKILL", "pattern": [{"LOWER": "командна"}, {"LOWER": "робота"}]},
    {"label": "SOFT_SKILL", "pattern": [{"LOWER": "англійська"}]},
]

rule.add_patterns(patterns)

text = """
Привіт! Мене звати Олександр Мельник, живу у Львові. Працюю як Backend-розробник у компанії EPAM.
Пишу на Python, SQL, C# та JavaScript, використовую Django, FastAPI і React.
Працюю з PostgreSQL, SQLite та Redis, роблю REST API, Docker і CI/CD.
Інструменти: Git, GitHub, Postman, VS Code.
Сильні сторони: командна робота та англійська мова.
Пошта: oleksandr.melnyk@gmail.com, сайт: https://github.com/oleksandr-dev
"""

text_to_model = model(text)
for i in text_to_model.ents:
    print(i.text, i.label_)

matcher = Matcher(model.vocab)

text_after_matcher = matcher(text_to_model)
for i, start, end in text_after_matcher:
    print(text_to_model[start:end].text)
