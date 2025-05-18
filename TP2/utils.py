from collections import defaultdict
from pathlib import Path


def get_words_by_len(words_path):
    words_path = Path(words_path).expanduser()
    words_by_len = defaultdict(set)

    with words_path.open(encoding="utf8") as f:
        for l in f:
            word = l.strip().lower()
            words_by_len[len(word)].add(word)

    return words_by_len

def get_txt_lines_from_stdin(stdin):
    lines = []
    for l in stdin:
        line = l.strip().lower() # Normalizar
        lines.append(line)
    return lines