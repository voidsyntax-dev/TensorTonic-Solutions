import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    def mod(x):
        return (sum([n*n for n in x]))**0.5
    return 0.0 if (mod(a)==0 or mod(b)==0) else (sum([n*m for n, m in zip(a, b)]) / (mod(a) * mod(b)))
    