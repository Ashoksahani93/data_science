import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

image = mpimg.imread("sample.jpg")

print("Image Shape:", image.shape)

plt.figure(figsize=(6,6))
plt.imshow(image)
plt.title("Original Image")
plt.axis("off")
plt.show()

grayscale = np.mean(image[:, :, :3], axis=2)

print("Grayscale Shape:", grayscale.shape)

bright_image = image + 50

bright_image = np.clip(bright_image, 0, 255)

dark_image = image - 50

dark_image = np.clip(dark_image, 0, 255)

horizontal_flip = np.fliplr(image)

vertical_flip = np.flipud(image)

height, width = image.shape[:2]

cropped = image[
    height//4 : 3*height//4,
    width//4  : 3*width//4
]

fig, axes = plt.subplots(2, 3, figsize=(15,10))

axes[0,0].imshow(image)
axes[0,0].set_title("Original")
axes[0,0].axis("off")

axes[0,1].imshow(grayscale, cmap="gray")
axes[0,1].set_title("Grayscale")
axes[0,1].axis("off")

axes[0,2].imshow(bright_image.astype(np.uint8))
axes[0,2].set_title("Brightened")
axes[0,2].axis("off")

axes[1,0].imshow(dark_image.astype(np.uint8))
axes[1,0].set_title("Darkened")
axes[1,0].axis("off")

axes[1,1].imshow(horizontal_flip)
axes[1,1].set_title("Horizontal Flip")
axes[1,1].axis("off")
axes[1,2].imshow(vertical_flip)
axes[1,2].set_title("Vertical Flip")
axes[1,2].axis("off")

plt.tight_layout()
plt.show()

plt.figure(figsize=(6,6))

plt.imshow(cropped)

plt.title("Cropped Image")

plt.axis("off")

plt.show()

blurred = image.copy()

for i in range(1, image.shape[0]-1):
    for j in range(1, image.shape[1]-1):

        blurred[i, j] = (
            image[i-1, j] +
            image[i+1, j] +
            image[i, j-1] +
            image[i, j+1] +
            image[i, j]
        ) / 5

plt.figure(figsize=(6,6))

plt.imshow(blurred.astype(np.uint8))

plt.title("Blurred Image")

plt.axis("off")

plt.show()