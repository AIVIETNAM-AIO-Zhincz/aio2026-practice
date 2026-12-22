"""Distance / similarity functions between 2 vectors (Day 03).

Shared by the similar-image exercise and the RAG simulation.
"""

import numpy as np


def l1_distance(v1, v2):
    """L1 (Manhattan) = sum of |differences|. Small = similar."""
    v1, v2 = np.asarray(v1, float), np.asarray(v2, float)
    return float(np.sum(np.abs(v1 - v2)))


def l2_distance(v1, v2):
    """L2 (Euclid) = the straight-line length between 2 vectors. Small = similar."""
    v1, v2 = np.asarray(v1, float), np.asarray(v2, float)
    return float(np.linalg.norm(v1 - v2))


def cosine_similarity(v1, v2):
    """Cosine of the angle between 2 vectors, in [-1, 1]. Close to 1 = similar."""
    v1, v2 = np.asarray(v1, float), np.asarray(v2, float)
    na, nb = np.linalg.norm(v1), np.linalg.norm(v2)
    if na == 0 or nb == 0:  # zero vector -> the angle is undefined, treat it as not similar
        return 0.0
    return float(np.dot(v1, v2) / (na * nb))


def cosine_similarity_scores(query_vec, db_matrix):
    """Cosine of one query vector against every row of a matrix. Used in the retrieve step."""
    q = np.asarray(query_vec, float)
    db = np.asarray(db_matrix, float)
    if db.shape[0] == 0:
        return np.empty(0)
    denom = np.linalg.norm(db, axis=1) * np.linalg.norm(q)
    denom[denom == 0] = 1e-10  # avoid dividing by 0
    return db @ q / denom
