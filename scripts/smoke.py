import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.semantic import search_semantic
from src.db import search_by_name, get_by_codigo, search_fuzzy

print("SEM:", search_semantic("amoxi", 3))
print("LIKE:", search_by_name("amoxi", 3))
print("FUZZY:", search_fuzzy("amoxi", 3))
print("COD:", get_by_codigo("37700"))
