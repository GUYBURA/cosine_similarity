from typing import List


def dot_product(vec1, vec2):
    """Calculate the dot product of two vectors."""
    dot_product = 0
    for i in range(len(vec1)):
        if len(vec1) != len(vec2):
            raise ValueError("Vectors must be of the same length.")
        dot_product += vec1[i] * vec2[i]
    
    return dot_product

def magnitude(vec):
    """Calculate the magnitude of a vector."""
    return sum(x ** 2 for x in vec) ** 0.5


def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    """Calculate the cosine similarity between two vectors."""
    dot_product_result = dot_product(vec1, vec2)
    mag1 = magnitude(vec1)
    mag2 = magnitude(vec2)
    if mag1 == 0 or mag2 == 0:
        raise ValueError("Magnitude of one or both vectors is zero, cannot compute cosine similarity.")
    cosine_sim = dot_product_result / (mag1 * mag2)
    return round(cosine_sim, 4)

def main():
    vec1 = [1, 2, 3]
    vec2 = [2, 3, 4]
    print(cosine_similarity(vec1, vec2))