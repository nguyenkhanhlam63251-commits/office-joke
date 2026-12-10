import os
import pathlib

line = "Our office installed an AI assistant to cut meetings, so now we hold a weekly meeting to discuss what the AI assistant said about our meetings."
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(line, encoding="utf-8")
os.chmod("/output/entry.txt", 0o644)
