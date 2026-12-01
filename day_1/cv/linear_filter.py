"""
@file filter2D.py
@brief Sample code that shows how to implement your own linear filters by using filter2D function
"""

import sys
import cv2 
import numpy as np

def main(argv):
    window_name = 'filter2D Demo'

    _imageName = argv[0] if len(argv) > 0 else 'lena.jpg'

    # Loads an image
    src = cv2.imread(cv2.samples.findFile('day_1/cv/images/johnston_gate.jpeg'))

    # Check if image is loaded fine
    if src is None:
        print ('Error opening image!')
        print ('Usage: filter2D.py [image_name -- default lena.jpg] \n')
        return -1

    ddepth = -1

    ind = 0
    #linear averaging (box blur) filter application
    while True:

        kernel_size = 3 + 2 * (ind % 5)
        kernel = np.ones((kernel_size, kernel_size), dtype=np.float32)
        kernel /= (kernel_size * kernel_size)

        dst = cv2.filter2D(src, ddepth, kernel)

        cv2.imshow(window_name, dst)

        c = cv2.waitKey(500)
        if c == 27:
            break

        ind += 1

    return 0

if __name__ == "__main__":
    main(sys.argv[1:])

#hit escape to end

