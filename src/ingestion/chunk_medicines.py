from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parents[2]
MEDICINES_FILE = BASE_DIR / "data" / "medicines" / "medicines.md"

def chunk_medicines(file_path=MEDICINES_FILE):
    content = Path(file_path).read_text(encoding="utf-8")

    # Split Markdown by medicine headings: ## 1. , ## 2. , etc.
    entries = re.split(r"(?m)^## \d+\.\s+", content)[1:]

    chunks = []

    for entry in entries:
        lines = entry.strip().splitlines()

        medicine_name = lines[0].strip()
        fields = {}

        for line in lines[1:]:
            match = re.match(r"^- \*\*(.+?):\*\*\s*(.*)$", line.strip())

            if match:
                fields[match.group(1)] = match.group(2).strip()

        chunk = {
            "page_content": entry.strip(),
            "metadata": {
                "medicine_name": medicine_name,
                "active_ingredients": fields.get("Active ingredient(s)", ""),
                "strength": fields.get("Strength", ""),
                "dosage_form": fields.get("Dosage form", ""),
                "category": fields.get("Main use/category", ""),
                "search_keywords": fields.get("Search keywords", ""),
            },
        }

        chunks.append(chunk)

    return chunks

if __name__ == "__main__":
    chunks = chunk_medicines()

    print(f"Total chunks: {len(chunks)}")

    for chunk in chunks:
        print("-", chunk["metadata"]["medicine_name"])