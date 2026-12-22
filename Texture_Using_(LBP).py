# import cv2
# import matplotlib.pyplot as plt
# import numpy as np
# from skimage.feature import local_binary_pattern
# image = cv2.imread("image.png", cv2.IMREAD_GRAYSCALE)
# lbp = local_binary_pattern(image, 8 * 1 , 1 , method="uniform")
# lbp_hist, _ = np.histogram(lbp.ravel(), bins=np.arange(0, 8 * 1 + 3))
# lbp_hist = lbp_hist.astype(float)
# lbp_hist /= lbp_hist.sum() + 1e-6
# fig, axes = plt.subplots(1, 2)
# axes[0].imshow(image, cmap="gray")
# axes[1].imshow(lbp, cmap="gray")
# plt.figure()
# plt.bar(np.arange(0, len(lbp_hist)), lbp_hist)
# plt.show()


















# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from skimage.feature import local_binary_pattern
# # Load the image in grayscale
# image_path = 'image.png'  # Replace with your image path
# image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
# # Define LBP parameters
# radius = 1
# n_points = 8 * radius
# # Extract LBP features
# lbp = local_binary_pattern(
#     image,
#     n_points,
#     radius,
#     method='uniform'
# )
# # Calculate the histogram of LBP
# lbp_hist, _ = np.histogram(
#     lbp.ravel(),
#     bins=np.arange(0, n_points + 3)
# )
# # Normalize the histogram
# lbp_hist = lbp_hist.astype(float)
# lbp_hist /= (lbp_hist.sum() + 1e-6)
# # Display results
# fig, axes = plt.subplots(1, 3, figsize=(12, 6))
# # Show original image
# axes[0].imshow(image, cmap='gray')
# axes[0].set_title("Original Image")
# axes[0].axis("off")
# # Show LBP image
# axes[1].imshow(lbp, cmap='gray')
# axes[1].set_title("LBP Image")
# axes[1].axis("off")
# # Display histogram in a new figure
# axes[2].bar(np.arange(0, len(lbp_hist)), lbp_hist, color='red')
# axes[2].set_title("Local Binary Patterns")
# axes[2].set_xlabel("LBP Prototype #")
# axes[2].set_ylabel("% of Pixels")
# plt.show()