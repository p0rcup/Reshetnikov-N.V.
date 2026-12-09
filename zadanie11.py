"""Практическая работа 11. GitHub API, JSON и графический интерфейс."""

import json
import re
import tkinter as tk
from pathlib import Path
from tkinter import ttk
from urllib.request import Request, urlopen

FIELDS = ("company", "created_at", "email", "id", "name", "url")
REPOSITORIES = (
    "dotnet/corefx",
    "kubernetes/kubernetes",
    "apache/spark",
    "Microsoft/vscode",
    "NixOS/nixpkgs",
    "rust-lang/rust",
    "firehol/blocklist-ipsets",
    "openshift/origin",
    "ansible/ansible",
    "Automattic/wp-calypso",
)


def github_api(endpoint):
    request = Request(
        "https://api.github.com/" + endpoint,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "python-practice-11",
        },
    )
    with urlopen(request, timeout=10) as response:
        return json.load(response)


def owner_details(repository):
    repository = repository.strip().removeprefix("https://github.com/").strip("/")
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", repository):
        raise ValueError("Введите имя репозитория в формате владелец/репозиторий.")
    owner = github_api(f"repos/{repository}")["owner"]["login"]
    profile = github_api(f"users/{owner}")
    return {field: profile[field] for field in FIELDS}


def main():
    root = tk.Tk()
    root.title("Практическая работа 11")
    frame = ttk.Frame(root, padding=15)
    frame.pack(fill="both", expand=True)
    ttk.Label(frame, text="Репозиторий GitHub").pack(anchor="w")
    entry = ttk.Combobox(frame, values=REPOSITORIES, width=45)
    entry.set("Automattic/wp-calypso")
    entry.pack(fill="x", pady=(4, 8))
    output = tk.Text(frame, width=65, height=10, wrap="word")
    destination = Path(__file__).resolve().with_name("result.json")

    def show(text):
        output.configure(state="normal")
        output.delete("1.0", "end")
        output.insert("1.0", text)
        output.configure(state="disabled")

    def fetch():
        try:
            details = owner_details(entry.get())
            result = json.dumps(details, ensure_ascii=False, indent=2)
            destination.write_text(result + "\n", encoding="utf-8")
            show(result + "\n\nСохранено в result.json")
        except (ValueError, OSError, KeyError) as error:
            show(f"Не удалось получить данные: {error}")

    ttk.Button(frame, text="Получить JSON", command=fetch).pack(anchor="w")
    output.pack(fill="both", expand=True, pady=(8, 0))
    output.configure(state="disabled")
    entry.bind("<Return>", lambda event: fetch())
    entry.focus_set()
    root.mainloop()


if __name__ == "__main__":
    main()

