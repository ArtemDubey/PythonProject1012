import csv
import os
import tkinter as tk
from tkinter import filedialog, scrolledtext
import spacy

model = spacy.load("uk_core_news_sm")
rule = model.add_pipe("entity_ruler", before="ner")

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

skill_labels = {"LANGUAGE", "TECHNOLOGY", "TOOL", "DATABASE", "FRAMEWORK"}


def open_file():
    path = filedialog.askopenfilename(filetypes=[("TXT files", "*.txt")])
    if path:
        with open(path, "r", encoding="utf-8") as f:
            resume_box.delete("1.0", tk.END)
            resume_box.insert(tk.END, f.read())


def run_check():
    resume_text = resume_box.get("1.0", tk.END)
    doc = model(resume_text)

    candidate_skills = []
    all_entities_text = []

    for ent in doc.ents:
        all_entities_text.append(f"{ent.text} -> {ent.label_}")

        is_skill = ent.label_ in skill_labels
        already_added = ent.text.lower() in [s.lower() for s in candidate_skills]
        if is_skill and not already_added:
            candidate_skills.append(ent.text)

    vacancy_skills = [skill.strip() for skill in req_entry.get().split(",") if skill.strip()]
    candidate_skills_lower = {skill.lower() for skill in candidate_skills}

    matched_skills = [skill for skill in vacancy_skills if skill.lower() in candidate_skills_lower]
    missing_skills = [skill for skill in vacancy_skills if skill.lower() not in candidate_skills_lower]

    if len(vacancy_skills) > 0:
        match_percent = round(len(matched_skills) / len(vacancy_skills) * 100, 1)
    else:
        match_percent = 0

    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, f"Відповідність: {match_percent}%\n")
    output_box.insert(tk.END, f"Навички кандидата: {', '.join(candidate_skills)}\n")
    output_box.insert(tk.END, f"Наявні вимоги: {', '.join(matched_skills)}\n")
    output_box.insert(tk.END, f"Відсутні вимоги: {', '.join(missing_skills)}\n")
    output_box.insert(tk.END, "___________________________________________\n")
    output_box.insert(tk.END, "\n".join(all_entities_text))

    csv_path = "results.csv"
    need_header = not os.path.exists(csv_path) or os.path.getsize(csv_path) == 0

    with open(csv_path, "a", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        if need_header:
            writer.writerow([
                "Навички кандидата",
                "Вимоги вакансії",
                "Наявні вимоги",
                "Відсутні вимоги",
                "Відповідність",
            ])
        writer.writerow([
            ", ".join(candidate_skills),
            ", ".join(vacancy_skills),
            ", ".join(matched_skills),
            ", ".join(missing_skills),
            f"{match_percent}%",
        ])


root = tk.Tk()
root.title("Аналіз резюме")
root.geometry("760x620")
root.configure(bg="#0d0d10")

tk.Button(
    root,
    text="Відкрити .txt",
    command=open_file,
    bg="#1c1c22",
    fg="#ff6b00",
    relief=tk.FLAT,
    padx=10,
    pady=4,
).pack(anchor="w", padx=15, pady=(12, 4))

resume_box = scrolledtext.ScrolledText(
    root,
    height=8,
    bg="#18181e",
    fg="#f5f5f5",
    insertbackground="#ff6b00",
    relief=tk.FLAT,
)
resume_box.pack(fill=tk.BOTH, expand=True, padx=15)
resume_box.insert(
    tk.END,
    "Привіт! Мене звати Олександр Мельник, живу у Львові. Працюю як Backend-розробник у компанії EPAM.\n"
    "Пишу на Python, SQL, C# та JavaScript, використовую Django, FastAPI і React.\n"
    "Працюю з PostgreSQL, SQLite та Redis, роблю REST API, Docker і CI/CD.\n"
    "Інструменти: Git, GitHub, Postman, VS Code.\n"
    "Сильні сторони: командна робота та англійська мова.\n"
    "Пошта: oleksandr.melnyk@gmail.com, сайт: https://github.com/oleksandr-dev",
)

tk.Label(
    root,
    text="Вимоги вакансії (через кому):",
    bg="#0d0d10",
    fg="#ff6b00",
    font=("Arial", 10, "bold"),
).pack(anchor="w", padx=15, pady=(10, 2))

req_entry = tk.Entry(
    root,
    bg="#18181e",
    fg="#f5f5f5",
    insertbackground="#ff6b00",
    relief=tk.FLAT,
)
req_entry.pack(fill=tk.X, padx=15, ipady=5)
req_entry.insert(0, "Python, FastAPI, Docker, PostgreSQL")

tk.Button(
    root,
    text="Перевірити та зберегти в CSV",
    command=run_check,
    bg="#ff6b00",
    fg="#000000",
    font=("Arial", 10, "bold"),
    relief=tk.FLAT,
    padx=12,
    pady=6,
).pack(anchor="w", padx=15, pady=10)

output_box = scrolledtext.ScrolledText(
    root,
    height=10,
    bg="#18181e",
    fg="#f5f5f5",
    relief=tk.FLAT,
)
output_box.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

root.mainloop()