# Indo-Malay Text Normalizer

A lightweight, zero-dependency Python library for cleaning and normalizing Indonesian and colloquial Malay text transcripts prior to NLP or speech-to-text evaluation.

## Features
- Expands common Indonesian and colloquial Malay abbreviations/slang.
- Removes conversational filler words (`ehm`, `anu`, `uh`, `um`).
- Cleans redundant whitespace while preserving sentence readability.

## Installation

```bash
pip install -e .
```

## Quick Start

```python
from indo_malay_normalizer import normalize_text

raw_transcript = "Ehm saya gak tau yg dimaksud dgn hal itu"
clean_text = normalize_text(raw_transcript)
print(clean_text)
# Output: "saya tidak tau yang dimaksud dengan hal itu"
```

## Running Tests

```bash
pytest
```

## License
MIT License
