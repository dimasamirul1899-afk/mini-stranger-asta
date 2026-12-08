from pathlib import Path

ENTRY = "Somewhere, a dog would abandon a very important stick just to say hello to you."

Path('/output').mkdir(parents=True, exist_ok=True)
Path('/output/entry.txt').write_text(ENTRY, encoding='utf-8')
