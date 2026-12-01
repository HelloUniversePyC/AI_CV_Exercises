import argparse
import os
import random as rng
import sys
import cv2
import numpy as np

rng.seed(12345)
IMAGE_FOLDER = "images"

#1. Canny <- edge detection algorithm 1) Denoise 2) Calculate gradients 3) thin blurry edges to maximum 4) classify edges
def thresh_callback(val):
    threshold = val

    # Detect edges using Canny
    canny_output = cv2.Canny(src_gray, threshold, threshold * 2)

    # Find contours
    contours, hierarchy = cv2.findContours(
        canny_output, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE
    )

    # Draw contours
    drawing = np.zeros(
        (canny_output.shape[0], canny_output.shape[1], 3), dtype=np.uint8
    )
    for i in range(len(contours)):
        color = (rng.randint(0, 256), rng.randint(0, 256), rng.randint(0, 256))
        cv2.drawContours(drawing, contours, i, color, 2, cv2.LINE_8, hierarchy, 0)

    # Show in a window
    cv2.imshow("Contours", drawing)


# Load source image
parser = argparse.ArgumentParser(
    description="Code for Finding contours in your image tutorial."
)
parser.add_argument(
    "--input", help="Path to input image.", default="johnston_gate.jpeg"
)
args = parser.parse_args()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
img_path = os.path.join(BASE_DIR, IMAGE_FOLDER, args.input)

src = cv2.imread(img_path)
if src is None:
    print(f"Could not open or find the image at: {img_path}")
    sys.exit(0)

# Convert image to gray and blur it
src_gray = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
src_gray = cv2.blur(src_gray, (3, 3))

# Create Window
source_window = "Source"
cv2.namedWindow(source_window)
cv2.imshow(source_window, src)

max_thresh = 255
thresh = 100  # initial threshold
cv2.createTrackbar("Canny Thresh:", source_window, thresh, max_thresh, thresh_callback)
thresh_callback(thresh)

cv2.waitKey()