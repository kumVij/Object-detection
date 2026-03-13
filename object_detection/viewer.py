import cv2
import os

# Path to YOLO prediction results
folder_path = 'runs/detect/predict'

# Loop through all images in the folder
for file_name in os.listdir(folder_path):
    if file_name.endswith(('.jpg', '.png')):
        image_path = os.path.join(folder_path, file_name)
        image = cv2.imread(image_path)

        cv2.imshow('Prediction', image)
        cv2.waitKey(0)  # Wait until any key is pressed
        cv2.destroyAllWindows()
