from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent

PAPERS = {
    "pair1/paper_a.pdf":
        "https://aclanthology.org/N19-1357.pdf",

    "pair1/paper_b.pdf":
        "https://aclanthology.org/D19-1002.pdf",

    "pair2/paper_a.pdf":
        "https://arxiv.org/pdf/1708.05031",

    "pair2/paper_b.pdf":
        "https://arxiv.org/pdf/2005.09683",

    "pair3/paper_a.pdf":
        "https://arxiv.org/pdf/1510.02855",

    "pair3/paper_b.pdf":
        "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0220113&type=printable",
}

for filename, url in PAPERS.items():
    path = ROOT / "papers" / filename
    path.parent.mkdir(parents=True, exist_ok=True)

    if path.exists():
        print(f"Already exists: {filename}")
        continue

    try:
        response = requests.get(url, timeout=120)
        response.raise_for_status()

        if not response.content.startswith(b"%PDF-"):
            raise ValueError("Invalid PDF response")

        path.write_bytes(response.content)
        print(f"Downloaded: {filename}")

    except Exception as error:
        print(f"Failed: {filename}: {error}")