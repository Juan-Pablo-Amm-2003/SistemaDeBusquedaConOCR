import re
import json
import unicodedata
from pathlib import Path

# Define the path to the data directory
DATA_DIR = Path(__file__).resolve().parent.parent.parent / 'data'
ABBREVIATIONS_PATH = DATA_DIR / 'abbreviations.json'

# Pharmaceutical stopwords (can be expanded)
STOPWORDS = {
    'de', 'la', 'el', 'en', 'y', 'a', 'los', 'las', 'un', 'una', 'unos', 'unas',
    'con', 'por', 'para', 'sin'
}

def load_abbreviations(path: Path) -> dict:
    """Loads abbreviations from a JSON file."""
    if not path.exists():
        return {}
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def normalize_text(query: str) -> str:
    """
    Normalizes a pharmaceutical text query by handling case, accents, symbols,
    stopwords, and abbreviations.

    Args:
        query: The input string from OCR (e.g., "amoxi 500mg c/ ac. clav x14 comp").

    Returns:
        A normalized string (e.g., "amoxicilina 500 miligramos acido clavulanico x14 comprimidos").
    """
    # 1. Convert to lowercase
    text = query.lower()

    # 2. Remove symbols and keep alphanumeric characters and spaces
    text = re.sub(r'[^a-z0-9\s]', '', text)

    # 3. Separate numbers from text characters (e.g., "500mg" -> "500 mg")
    text = re.sub(r'([0-9]+)([a-z]+)', r'\1 \2', text)

    # 4. Remove accents (normalize to ASCII)
    text = ''.join(
        c for c in unicodedata.normalize('NFD', text) 
        if unicodedata.category(c) != 'Mn'
    )

    # 5. Load abbreviations
    abbreviations = load_abbreviations(ABBREVIATIONS_PATH)

    # 6. Replace abbreviations (sorted by length to prioritize longer matches)
    sorted_abbreviations = sorted(abbreviations.keys(), key=len, reverse=True)
    for abbr in sorted_abbreviations:
        pattern = r'\b' + re.escape(abbr) + r'\b'
        text = re.sub(pattern, abbreviations[abbr], text, flags=re.IGNORECASE)

    # 7. Remove stopwords
    words = text.split()
    filtered_words = [word for word in words if word not in STOPWORDS]
    text = ' '.join(filtered_words)
    
    # 8. Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()

    return text