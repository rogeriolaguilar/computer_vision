from pathlib import Path
import numpy as np
import cv2
import imutils


BASE_DIR = Path(__file__).resolve().parent.parent.parent
RESOURCES_DIR =  str(BASE_DIR / "resources")

def image_path(image_name):
    return f"{RESOURCES_DIR}/{image_name}"

def show_image(img, window="image"):
    cv2.imshow(window, img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# zero makes the image gray
img = cv2.imread(image_path("tico-tico.jpg"), 0)

show_image(img)

# write processed image
cv2.imwrite(image_path('tico-tico-gray.jpg'), img)

image_matrix = np.zeros((512,512,3), np.uint8)

img = cv2.line(image_matrix, (0,0), (511,511), (255, 0, 0), 10)
img = cv2.rectangle(img, (300,300), (400, 400), (0, 255, 0), 3)
show_image(img)