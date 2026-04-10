import cv2
import numpy as np
from sklearn.cluster import KMeans

def compress_image(input_path, output_path, k=8):
    img = cv2.imread(input_path)
    if img is None:
        raise FileNotFoundError(f"Cannot open image file: {input_path}\nCheck that the path exists and the file is readable.")
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    data = img.reshape((-1, 3))

    kmeans = KMeans(n_clusters=k)
    kmeans.fit(data)

    centers = kmeans.cluster_centers_
    labels = kmeans.labels_

    new_img = centers[labels]
    new_img = new_img.reshape(img.shape)
    new_img = new_img.astype("uint8")

    cv2.imwrite(output_path, cv2.cvtColor(new_img, cv2.COLOR_RGB2BGR))

    return True