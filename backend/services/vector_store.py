import numpy as np

class VectorStore:
    def __init__(self):
        self.vectors = []
        self.texts = []

    def add(self, embedding, text):
        self.vectors.append(np.array(embedding))
        self.texts.append(text)

    def search(self, query_embedding, top_k=3):
        query_vector = np.array(query_embedding)

        similarities = []
        for vector in self.vectors:
            similarity = np.dot(query_vector, vector) / (
                np.linalg.norm(query_vector) * np.linalg.norm(vector)
            )
            similarities.append(similarity)

        top_indices = np.argsort(similarities)[-top_k:][::-1]

        results = []
        for idx in top_indices:
            results.append({
                "text": self.texts[idx],
                "score": similarities[idx]
            })

        return results