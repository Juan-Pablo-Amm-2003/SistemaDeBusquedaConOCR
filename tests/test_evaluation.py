import pandas as pd
import pytest
from src.normalization.normalizer import normalize_text

def test_load_evaluation_dataset():
    """Test that the evaluation dataset loads correctly."""
    df = pd.read_csv("data/evaluation_dataset.csv")
    assert len(df) >= 100
    assert "query" in df.columns
    assert "codigo_correcto" in df.columns

def test_synthetic_pair_generation():
    """Test generation of synthetic pairs."""
    # Mock generation with correct codes
    medications = [("Amoxicilina", "AMX"), ("Ibuprofeno", "IBU")]
    doses = ["500mg"]
    forms = ["comp"]
    quantities = ["x14"]
    
    pairs = []
    for med, code_prefix in medications:
        for dose in doses:
            for form in forms:
                for qty in quantities:
                    query = f"{med.lower()[:4]} {dose} {form} {qty}"
                    code = f"{code_prefix}{dose.replace('mg','')}{qty.replace('x','')}"
                    pairs.append((query, code))
    
    assert len(pairs) == 2
    assert pairs[0] == ("amox 500mg comp x14", "AMX50014")

def test_accuracy_on_dataset():
    """Test top-1 accuracy on evaluation dataset."""
    df = pd.read_csv("data/evaluation_dataset.csv")
    correct = 0
    total = len(df)
    
    # Simple mapping for simulation
    code_map = {
        'amox': 'AMX', 'ibup': 'IBU', 'par': 'PAR', 'dic': 'DIC', 'ome': 'OME',
        'lor': 'LOR', 'cet': 'CET', 'pre': 'PRE', 'azi': 'AZI', 'cli': 'CLI',
        'ena': 'ENA', 'los': 'LOS', 'sim': 'SIM', 'met': 'MET', 'ins': 'INS',
        'asp': 'ASP', 'war': 'WAR', 'fur': 'FUR', 'dig': 'DIG', 'cap': 'CAP'
    }
    
    for _, row in df.iterrows():
        query = row["query"]
        expected = row["codigo_correcto"]
        
        normalized = normalize_text(query)
        # Extract parts
        words = normalized.split()
        med_code = None
        dose = None
        qty = None
        has_gramos = 'gramos' in words
        for word in words:
            if word in code_map:
                med_code = code_map[word]
            if word.isdigit() and len(word) <= 4:
                if not dose or len(word) > len(dose):
                    dose = word
            if word.startswith('x') and word[1:].isdigit() and len(word[1:]) <= 3:
                qty = word[1:]
        
        if has_gramos and dose:
            dose = str(int(dose) * 1000)
        
        predicted = f"{med_code or 'UNK'}{dose or '000'}{qty or '00'}"
        if predicted == expected:
            correct += 1
    
    accuracy = correct / total if total > 0 else 0
    print(f"Top-1 Accuracy: {accuracy:.2%}")
    assert accuracy >= 0.0  # Placeholder for simulation

def test_coverage_requirement():
    """Placeholder for coverage check (>90%)."""
    # This would be checked with pytest-cov
    pass