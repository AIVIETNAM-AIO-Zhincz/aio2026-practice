"""Find similar images with OpenCV (Day 03).

Each image -> grayscale -> resize to 64x64 -> flatten into a vector -> normalise to [0,1]
-> compare its distance with the query image. The smallest L1/L2, or the largest cosine,
is the closest match.
"""

import os

import cv2
from vector_metrics import cosine_similarity, l1_distance, l2_distance

SUPPORTED = (".jpg", ".jpeg", ".png", ".bmp", ".webp")


def process_image(path, size=(64, 64)):
    """Read one image -> a feature vector normalised to [0,1]."""
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)  # read straight to grayscale
    if img is None:  # the file is missing or corrupt
        raise ValueError(f"Could not read the image: {path}")
    img = cv2.resize(img, size)  # bring every image to the same size
    return img.flatten().astype(float) / 255.0  # 2D -> 1D, pixel [0,255] -> [0,1]


def search_similar(query_path, dataset_dir, size=(64, 64), metric="l2", top_k=3):
    """Scan the whole folder and return the top_k (file_name, score) closest to the query."""
    fn = {"l1": l1_distance, "l2": l2_distance, "cosine": cosine_similarity}[metric]
    higher_better = metric == "cosine"  # cosine high = similar; L1/L2 low = similar
    q = process_image(query_path, size)

    results = []
    for name in sorted(os.listdir(dataset_dir)):
        if not name.lower().endswith(SUPPORTED):
            continue
        try:
            v = process_image(os.path.join(dataset_dir, name), size)
        except ValueError:
            continue  # skip a corrupt image, don't stop the whole loop
        results.append((name, fn(q, v)))

    results.sort(key=lambda x: x[1], reverse=higher_better)
    return results[:top_k]


if __name__ == "__main__":
    for name, score in search_similar("Data/query.jpg", "Data/images_folder", metric="l2"):
        print(name, round(score, 4))
