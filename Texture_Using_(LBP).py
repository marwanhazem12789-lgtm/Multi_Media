import cv2
import matplotlib.pyplot as plt
import numpy as np
from skimage.feature import local_binary_pattern

image = cv2.imread("image.png", cv2.IMREAD_GRAYSCALE)

lbp = local_binary_pattern(image, 8 * 1 , 1 , method="uniform")


lbp_hist, _ = np.histogram(lbp.ravel(), bins=np.arange(0, 8 * 1 + 3))

lbp_hist = lbp_hist.astype(float)

lbp_hist /= lbp_hist.sum() + 1e-6


fig, axes = plt.subplots(1, 2)

axes[0].imshow(image, cmap="gray")

axes[1].imshow(lbp, cmap="gray")

plt.figure()

plt.bar(np.arange(0, len(lbp_hist)), lbp_hist)

plt.show()