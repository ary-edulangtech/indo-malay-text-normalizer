import re

SLANG_MAP = {
    "gak": "tidak",
    "nggak": "tidak",
    "ga": "tidak",
    "tak": "tidak",
    "yg": "yang",
    "dgn": "dengan",
    "utk": "untuk",
    "sdh": "sudah",
    "udah": "sudah",
    "blm": "belum",
    "bgt": "banget",
    "nak": "hendak",
    "camni": "macam ini",
    "camtu": "macam itu",
}

FILLER_WORDS = {"eh", "ehm", "emm", "anu", "hmm", "uh", "um"}


def normalize_text(
    text: str,
    expand_slang: bool = True,
    remove_fillers: bool = True,
    lowercase: bool = True,
) -> str:
    """Normalize Indonesian and colloquial Malay transcript text."""
    if not text or not text.strip():
        return ""

    cleaned = re.sub(r"\s+", " ", text.strip())
    if lowercase:
        cleaned = cleaned.lower()

    tokens = cleaned.split(" ")
    processed = []

    for token in tokens:
        word = re.sub(r"^[^\w]+|[^\w]+$", "", token)
        if remove_fillers and word in FILLER_WORDS:
            continue
        if expand_slang and word in SLANG_MAP:
            token = token.replace(word, SLANG_MAP[word])
        processed.append(token)

    result = " ".join(processed)
    return re.sub(r"\s+", " ", result).strip()
