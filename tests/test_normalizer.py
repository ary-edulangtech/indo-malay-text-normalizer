from indo_malay_normalizer import normalize_text


def test_normalize_indonesian_slang():
    raw = "Ehm saya gak tau yg dimaksud dgn hal itu"
    assert normalize_text(raw) == "saya tidak tau yang dimaksud dengan hal itu"


def test_normalize_colloquial_malay():
    raw = "Uh dia tak nak pergi camtu"
    assert normalize_text(raw) == "dia tidak hendak pergi macam itu"


def test_empty_input():
    assert normalize_text("   ") == ""
