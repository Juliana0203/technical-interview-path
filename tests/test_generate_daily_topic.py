import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import generate_daily_topic


class GenerateDailyTopicTests(unittest.TestCase):
    def test_creates_topic_in_python_and_preserves_existing_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            data = root / "data"
            data.mkdir()
            queue = data / "study_queue.json"
            progress = data / "study_progress.json"
            queue.write_text(
                json.dumps([{"slug": "ejemplo", "title": "Tema de ejemplo"}]),
                encoding="utf-8",
            )
            topic = root / "python" / "ejemplo"
            (topic / "teoria").mkdir(parents=True)
            theory = topic / "teoria" / "ejemplo.md"
            theory.write_text("Contenido existente", encoding="utf-8")

            with patch.multiple(
                generate_daily_topic,
                ROOT=root,
                QUEUE_FILE=queue,
                PROGRESS_FILE=progress,
                LOGS_DIR=root / "logs",
            ), contextlib.redirect_stdout(io.StringIO()):
                generate_daily_topic.main()

            self.assertEqual(theory.read_text(encoding="utf-8"), "Contenido existente")
            self.assertTrue((topic / "ejemplo.py").is_file())
            self.assertTrue((topic / "ejercicios" / "ejemplo_leetcode.py").is_file())
            self.assertFalse((root / "ejemplo").exists())
            completed = json.loads(progress.read_text(encoding="utf-8"))["completed"]
            self.assertEqual([item["slug"] for item in completed], ["ejemplo"])
            log = next((root / "logs").glob("avance-*.md")).read_text(encoding="utf-8")
            self.assertIn("python/ejemplo/", log)
            self.assertIn("ejercicios/", log)


if __name__ == "__main__":
    unittest.main()
