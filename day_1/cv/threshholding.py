from __future__ import print_function
import cv2
import argparse
import sys
import os

max_value = 255
max_type = 4
max_binary_value = 255
trackbar_type = 'Type: \n 0: Binary \n 1: Binary Inverted \n 2: Truncate \n 3: To Zero \n 4: To Zero Inverted'
trackbar_value = 'Value'
window_name = 'Threshold Demo'

IMAGE_FOLDER = "images"

def Threshold_Demo(val):
    # Thresholding Types (OpenCV cv2.threshold):
    # 0: Binary - Sets pixels above the threshold to the max value (white), and all others to 0 (black). Used for basic foreground/background separation.
    # 1: Binary Inverted - Sets pixels above the threshold to 0 (black), and all others to the max value (white). Used when your target object is darker than the background.
    # 2: Threshold Truncated - Caps pixels above the threshold to the threshold value itself; lower pixels remain unchanged. Used to clip bright highlights without losing dark detail.
    # 3: Threshold to Zero - Keeps pixels above the threshold unchanged, and sets all others to 0 (black). Used to filter out dark background noise while preserving bright details.
    # 4: Threshold to Zero Inverted - Sets pixels above the threshold to 0 (black), and keeps all others unchanged. Used to eliminate bright areas while preserving darker details.
    threshold_type = cv2.getTrackbarPos(trackbar_type, window_name)
    threshold_value = cv2.getTrackbarPos(trackbar_value, window_name)
    _, dst = cv2.threshold(src_gray, threshold_value, max_binary_value, threshold_type )
    cv2.imshow(window_name, dst)

parser = argparse.ArgumentParser(description='Code for Basic Thresholding Operations tutorial.')
parser.add_argument('--input', help='Path to input image.', default='LinuxLogo.jpeg')
args = parser.parse_args()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
img_path = os.path.join(BASE_DIR, IMAGE_FOLDER, args.input)

src = cv2.imread(img_path)
if src is None:
    print(f"Could not open or find the image at: {img_path}")
    sys.exit(0)
# Convert the image to Gray
src_gray = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)

cv2.namedWindow(window_name)

cv2.createTrackbar(trackbar_type, window_name , 3, max_type, Threshold_Demo)
# Create Trackbar to choose Threshold value
cv2.createTrackbar(trackbar_value, window_name , 0, max_value, Threshold_Demo)

# Call the function to initialize
Threshold_Demo(0)
# Wait until user finishes program
cv2.waitKey()