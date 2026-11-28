"""
OpenCV basic image operations (Python version of the "Operations with images" tutorial).
https://docs.opencv.org/4.13.0/d5/d98/tutorial_mat_operations.html
"""

import sys
from pathlib import Path
import cv2
import numpy as np

IMAGE_PATH = "day_1/cv/images/johnston_gate.jpeg"  # <- change to the name of your test image
OUTPUT_FOLDER = Path("day_1/cv/output")

# ---------------------------------------------------------------------------
# 1. Input/Output: load an image from disk
# ---------------------------------------------------------------------------
# By default imread returns a 3-channel image in BGR<- blue, green, red, order (not RGB!).
# The file format is detected from the file's contents, not its extension.
img = cv2.imread(IMAGE_PATH)
if img is None:  # imread returns None instead of raising an error
    sys.exit(f"Could not read '{IMAGE_PATH}'. Check the file name and location.")

# Passing IMREAD_GRAYSCALE loads the image directly as a single-channel image.
img_gray_direct = cv2.imread(IMAGE_PATH, cv2.IMREAD_GRAYSCALE)

print("Shape (rows, cols, channels):", img.shape)
print("Data type:", img.dtype)  # typically uint8 (OpenCV's 8U)

# ---------------------------------------------------------------------------
# 2. Accessing Single pixel intensity values
# ---------------------------------------------------------------------------
# In Python an image is a NumPy array indexed [row, column] == [y, x].
# Note the order: y (row) comes first, then x (column).
y, x = 50, 100
blue = img[y, x, 0]   # channel 0 = blue
green = img[y, x, 1]  # channel 1 = green
red = img[y, x, 2]    # channel 2 = red
print(f"Pixel at (x={x}, y={y}) -> B={blue}, G={green}, R={red}")

# Single-channel (grayscale) images only need two indices.
print("Grayscale intensity at same pixel:", img_gray_direct[y, x])

# The same indexing can be used to change a pixel's value.
img_modified = img.copy()
img_modified[y, x] = (0, 0, 255)  # set that pixel to pure red (BGR order)

# ---------------------------------------------------------------------------
# 3. Memory management: references vs. copies
# ---------------------------------------------------------------------------
# Plain assignment doesn't copy pixel data!!: both names share the same memory
# (like several Mat objects pointing to one data buffer in C++).
alias = img
# .copy() (equivalent of Mat::clone / copyTo) makes an independent duplicate.
clone = img.copy()
print("alias shares memory with img:", np.shares_memory(alias, img))
print("clone shares memory with img:", np.shares_memory(clone, img))

# ---------------------------------------------------------------------------
# 4. Primitive operations
# ---------------------------------------------------------------------------
# Make a black image the same size as the original (C++: img = Scalar(0)).
black = img.copy()
black[:] = 0

# Select a region of interest (ROI). C++: Rect r(10, 10, 100, 100); img(r)
# NumPy slicing is [y_start:y_end, x_start:x_end] and returns a VIEW, so
# editing `roi` would also edit `img` unless you call .copy().
roi = img[10:110, 10:110]

# Convert from color (BGR) to grayscale.
grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Change the data type from 8-bit unsigned (8U) to 32-bit float (32F).
# C++: src.convertTo(dst, CV_32F)
grey_float = grey.astype(np.float32)

# ---------------------------------------------------------------------------
# 5. Visualizing images
# ---------------------------------------------------------------------------
# An 8U image can be shown directly with imshow.
cv2.imshow("original", img)
# Negative gradient <- very bright to very dark
# Positive gradient -> very dark to very bright
# Sobel with a 32F output keeps negative gradients, but 32F images can't be
# displayed correctly, so first compute the filter (x-direction derivative)...
#Can be used for vertical edge detection
# dx=1, dy=0 measures horizontal intensity changes (left-to-right)
# Haver to use 32F so OpenCv doesn't clip negatives to 0 
#would make only  This means only dark-to-bright edges (left side of a white object) show up and not bright to dark
sobelx = cv2.Sobel(grey, cv2.CV_32F, 1, 0)

# ...find its minimum and maximum values...
min_val, max_val, _, _ = cv2.minMaxLoc(sobelx)

# ...and linearly rescale [min, max] -> [0, 255] while converting to 8U.
# This is the same as convertTo(draw, CV_8U, alpha, beta) in the C++ example.
#Required to visualize <- computers expect 0->255 pixel values, 0 pure dark, 255 pure light
scale = 255.0 / (max_val - min_val)
draw = cv2.convertScaleAbs(sobelx, alpha=scale, beta=-min_val * scale)
cv2.imshow("sobel x", draw)

# waitKey(0) blocks until a key is pressed in one of the image windows.
cv2.waitKey(0)
cv2.destroyAllWindows()

# ---------------------------------------------------------------------------
# 6. Saving results
# ---------------------------------------------------------------------------
# The output format is chosen by the file extension (.png, .jpg, ...).
cv2.imwrite(OUTPUT_FOLDER / "output_gray.png", grey)
cv2.imwrite(OUTPUT_FOLDER / "output_sobelx.png", draw)
print("Saved output_gray.png and output_sobelx.png")