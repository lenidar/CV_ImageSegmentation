from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

# --- Ask user for image path ---
img_path = input("Enter the path to your image: ")

# --- Load image using Pillow ---
img = Image.open(img_path).convert("L")  # convert to grayscale

# --- Convert to NumPy array ---
img_array = np.array(img)

# --- Apply threshold segmentation ---
threshold = 128  # you can adjust or compute automatically
segmented = (img_array > threshold) * 255  # binary mask

# --- Display original + segmented ---
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.title("Original (Grayscale)")
plt.imshow(img_array, cmap="gray")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.title("Segmented (Threshold)")
plt.imshow(segmented, cmap="gray")
plt.axis("off")

plt.tight_layout()
plt.show()