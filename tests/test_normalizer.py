import pytest
from src.normalization.normalizer import normalize_text

# Casos de prueba parametrizados
@pytest.mark.parametrize("input_text, expected_output", [
    # Caso 1: Mayúsculas y tildes
    ("AMOXICILINA 500 MG", "amoxicilina 500 miligramos"),
    
    # Caso 2: Abreviaturas comunes
    ("Ibuprofeno 600mg comp. x20", "ibuprofeno 600 miligramos comprimidos x20"),
    
    # Caso 3: Símbolos y caracteres especiales
    ("Jarabe para la tos (150ml)", "jarabe tos 150 mililitros"),
    
    # Caso 4: Stopwords
    ("pastillas para la alergia", "pastillas alergia"),
    
    # Caso 5: Query compleja del ticket
    ("amoxi 500mg c/ ac. clav x14 comp", "amoxi 500 miligramos acido clavulanico x14 comprimidos"),
    
    # Caso 6: Sin cambios necesarios
    ("paracetamol 1g", "paracetamol 1 gramos"),
    
    # Caso 7: Múltiples espacios y tabulaciones
    ("  diclofenac  75  mg  ", "diclofenac 75 miligramos"),

    # Caso 8: Abreviatura ambigua (prioriza match más largo)
    ("sol. oftalmica", "solucion oftalmica"),
])
def test_normalize_text(input_text, expected_output):
    """Test the normalize_text function with various inputs."""
    assert normalize_text(input_text) == expected_output


def test_empty_string():
    """Test normalization with an empty string."""
    assert normalize_text("") == ""


def test_normalize_text_with_punctuation():
    """Test normalization with punctuation."""
    assert normalize_text("amoxicilina 500mg.") == "amoxicilina 500 miligramos"


def test_normalize_text_with_multiple_spaces():
    """Test normalization with multiple spaces."""
    assert normalize_text("amoxicilina   500   mg") == "amoxicilina 500 miligramos"


def test_normalize_text_with_tabs():
    """Test normalization with tabs."""
    assert normalize_text("amoxicilina\t500\tmg") == "amoxicilina 500 miligramos"


def test_normalize_text_with_newlines():
    """Test normalization with newlines."""
    assert normalize_text("amoxicilina\n500\nmg") == "amoxicilina 500 miligramos"
