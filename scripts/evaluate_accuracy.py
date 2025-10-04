"""
Evaluate accuracy improvement after fine-tuning
Ticket 14: Medir mejora de accuracy +5%
"""
import pandas as pd
import numpy as np
from pathlib import Path
from sentence_transformers import SentenceTransformer
import sys
import os

# Add src to path
sys.path.append(str(Path(__file__).parent.parent / "src"))

from semantic import search_semantic

# Configuration
BASE_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
FINE_TUNED_MODEL_PATH = Path("models/fine_tuned")
DATA_DIR = Path("data")
EVALUATION_DATASET = DATA_DIR / "evaluation_dataset.csv"

def evaluate_model(model_path, model_name):
    """Evaluate accuracy on the evaluation dataset"""
    print(f"\nEvaluating {model_name}...")
    
    # Load model
    if model_path and Path(model_path).exists():
        model = SentenceTransformer(model_path)
    else:
        model = SentenceTransformer(BASE_MODEL)
    
    # Temporarily replace the global model for testing
    import semantic
    original_model = semantic._model
    semantic._model = model
    
    try:
        # Load evaluation dataset
        eval_df = pd.read_csv(EVALUATION_DATASET)
        
        correct_predictions = 0
        total_predictions = len(eval_df)
        
        print(f"Evaluating {total_predictions} queries...")
        
        for idx, row in eval_df.iterrows():
            query = row['query']
            correct_code = row['codigo_correcto']
            
            # Search with semantic model
            results = search_semantic(query, k=5)
            
            if results:
                # Check if correct code is in top results
                top_codes = [r['codigo'] for r in results[:3]]  # Top 3
                
                if correct_code in top_codes:
                    correct_predictions += 1
                
                # Progress indicator
                if (idx + 1) % 20 == 0:
                    print(f"   Progress: {idx + 1}/{total_predictions} queries")
        
        accuracy = (correct_predictions / total_predictions) * 100
        
        print(f"{model_name} Results:")
        print(f"   Correct predictions: {correct_predictions}/{total_predictions}")
        print(f"   Top-3 Accuracy: {accuracy:.2f}%")
        
        return accuracy
        
    finally:
        # Restore original model
        semantic._model = original_model

def main():
    """Compare base vs fine-tuned model accuracy"""
    print("Accuracy Evaluation: Base vs Fine-tuned Model")
    print("=" * 50)
    
    # Check if evaluation dataset exists
    if not EVALUATION_DATASET.exists():
        print(f"Evaluation dataset not found: {EVALUATION_DATASET}")
        return
    
    # Evaluate base model
    base_accuracy = evaluate_model(None, "Base Model")
    
    # Evaluate fine-tuned model (if exists)
    fine_tuned_accuracy = None
    if FINE_TUNED_MODEL_PATH.exists():
        fine_tuned_accuracy = evaluate_model(str(FINE_TUNED_MODEL_PATH), "Fine-tuned Model")
    else:
        print(f"\nFine-tuned model not found at: {FINE_TUNED_MODEL_PATH}")
        print("   Run 'python scripts/fine_tune_embeddings.py' first")
    
    # Compare results
    print("\n" + "=" * 50)
    print("ACCURACY COMPARISON")
    print("=" * 50)
    print(f"Base Model Accuracy:     {base_accuracy:.2f}%")
    
    if fine_tuned_accuracy is not None:
        improvement = fine_tuned_accuracy - base_accuracy
        print(f"Fine-tuned Accuracy:    {fine_tuned_accuracy:.2f}%")
        print(f"Improvement:            {improvement:+.2f}%")
        
        # Check KPI requirement (+5% improvement)
        if improvement >= 5.0:
            print("KPI MET: Accuracy improved by +5% or more")
        else:
            print("KPI FAILED: Accuracy improvement < +5%")
            
        print(f"Target achieved:       {improvement >= 5.0}")
    else:
        print("Fine-tuned Accuracy:    N/A (model not available)")
    
    print("\nRecommendations:")
    if fine_tuned_accuracy and improvement < 5.0:
        print("- Consider more training data or epochs")
        print("- Review training examples quality")
        print("- Experiment with different loss functions")
    elif fine_tuned_accuracy and improvement >= 5.0:
        print("- Deploy fine-tuned model to production")
        print("- Regenerate embeddings with new model")
        print("- Monitor performance in production")

if __name__ == "__main__":
    main()