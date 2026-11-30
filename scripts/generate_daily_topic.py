import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE_FILE = ROOT / "data" / "study_queue.json"
PROGRESS_FILE = ROOT / "data" / "study_progress.json"
LOGS_DIR = ROOT / "logs"


def load_json(path: Path, default):
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def main():
    queue = load_json(QUEUE_FILE, [])
    progress = load_json(PROGRESS_FILE, {"completed": []})
    completed_slugs = {item["slug"] for item in progress["completed"]}

    next_topic = next((t for t in queue if t["slug"] not in completed_slugs), None)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    if not next_topic:
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        maintenance_file = LOGS_DIR / f"mantenimiento-{today}.md"
        maintenance_file.write_text(
            f"# Mantenimiento de estudio (Python) — {today}\n\n"
            "Todos los temas de la cola actual ya fueron inicializados.\n",
            encoding="utf-8",
        )
        print("No hay temas pendientes en la cola; se generó registro de mantenimiento.")
        return

    topic_dir = ROOT / next_topic["slug"]
    (topic_dir / "teoria").mkdir(parents=True, exist_ok=True)
    (topic_dir / "python").mkdir(parents=True, exist_ok=True)
    (topic_dir / "leetcode").mkdir(parents=True, exist_ok=True)

    theory_path = topic_dir / "teoria" / f"{next_topic['slug']}.md"
    if not theory_path.exists():
        theory_path.write_text(
            f"# {next_topic['title']}\n\n"
            f"- **Fecha de generación:** {today}\n"
            f"- **Lenguaje principal:** Python\n"
            f"- **Estado:** Base inicial generada automáticamente; lista para completar teoría, complejidades y patrones en Python.\n",
            encoding="utf-8",
        )

    py_path = topic_dir / "python" / f"{next_topic['slug']}.py"
    if not py_path.exists():
        py_path.write_text(
            f'"""Implementación desde cero y patrones en Python para {next_topic["title"]}."""\n\n\n'
            'def main() -> None:\n'
            f'    print("Módulo Python listo: {next_topic["title"]}")\n\n\n'
            'if __name__ == "__main__":\n'
            '    main()\n',
            encoding="utf-8",
        )

    lc_path = topic_dir / "leetcode" / f"{next_topic['slug']}_leetcode.py"
    if not lc_path.exists():
        lc_path.write_text(
            f'"""Soluciones óptimas de LeetCode en Python para {next_topic["title"]}."""\n\n\n'
            'if __name__ == "__main__":\n'
            f'    print("Ejercicios de LeetCode listos para: {next_topic["title"]}")\n',
            encoding="utf-8",
        )

    progress["completed"].append({
        "slug": next_topic["slug"],
        "title": next_topic["title"],
        "language": "python",
        "date": today,
    })
    save_json(PROGRESS_FILE, progress)

    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    log_path = LOGS_DIR / f"avance-{today}.md"
    log_path.write_text(
        f"# Avance diario — {today}\n\n"
        f"- **Tema inicializado:** {next_topic['title']} (`{next_topic['slug']}/`)\n"
        f"- **Enfoque:** 100% Python (`teoria/`, `python/` y `leetcode/`).\n",
        encoding="utf-8",
    )
    print(f"Tema generado: {next_topic['title']}")


if __name__ == "__main__":
    main()