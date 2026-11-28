import cv2
import sys 
from pathlib import Path

alpha = 0.5
OUTPUT_FOLDER = Path("day_1/cv/output")

try:
    raw_input          # Python 2
except NameError:
    raw_input = input  # Python 3

print(''' Simple Linear Blender
-----------------------
* Enter alpha [0.0-1.0]: ''')

input_alpha = float(raw_input().strip())
if 0 <= alpha <= 1:
    alpha = input_alpha
# [load]
src1 = cv2.imread(cv2.samples.findFile('day_1/cv/images/LinuxLogo.jpeg'))
src2 = cv2.imread(cv2.samples.findFile('day_1/cv/images/WindowsLogo.jpeg'))
# [load]
if src1 is None:
    print("Error loading src1")
    sys.exit(-1)
elif src2 is None:
    print("Error loading src2")
    sys.exit(-1)

# [Resize the images]
height, width = src1.shape[:2]
src2 = cv2.resize(src2, (width, height))

# [blend_images]
beta = (1.0 - alpha)
dst = cv2.addWeighted(src1, alpha, src2, beta, 0.0)
# [blend_images]
# [display]
cv2.imshow('dst', dst)
cv2.waitKey(0)
# [display]
cv2.destroyAllWindows()

cv2.imwrite(OUTPUT_FOLDER / "blend.png", dst)

print("Saved blend.png!")

#When image loads press any key to continue