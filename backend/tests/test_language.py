"""Language detection: multi-word markers and punctuation handling."""
from app.core.language import detect_language


def test_multiword_pidgin_marker_matches():
    # "no be" and "how far" are multi-word markers; previously they could never match.
    assert detect_language("No be me do am") == "pidgin"
    assert detect_language("How far, my account") == "pidgin"


def test_multiword_hausa_marker_matches():
    assert detect_language("Ina kwana, please check my account") == "hausa"


def test_multiword_igbo_marker_matches():
    assert detect_language("Gwa m what happened to my transfer") == "igbo"


def test_punctuation_does_not_block_single_word_markers():
    assert detect_language("Abeg, help me!") == "pidgin"


def test_plain_english_stays_english():
    assert detect_language("Please check my account balance") == "english"


def test_marker_inside_longer_word_does_not_match():
    # "no be" must not match inside "piano bed"
    assert detect_language("piano bed delivery") == "english"
