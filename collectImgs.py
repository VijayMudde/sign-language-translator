# import os

# import cv2


# DATA_DIR = './data'
# if not os.path.exists(DATA_DIR):
#     os.makedirs(DATA_DIR)

# number_of_classes = 38
# dataset_size = 100

# cap = cv2.VideoCapture(0)
# for j in range(number_of_classes):
#     if not os.path.exists(os.path.join(DATA_DIR, str(j))):
#         os.makedirs(os.path.join(DATA_DIR, str(j)))

#     print('Collecting data for class {}'.format(j))

#     done = False
#     while True:
#         ret, frame = cap.read()
#         cv2.putText(frame, 'Ready? Press "Q" ! :)', (100, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 255, 0), 3,
#                     cv2.LINE_AA)
#         cv2.imshow('frame', frame)
#         if cv2.waitKey(25) == ord('q'):
#             break

#     counter = 0
#     while counter < dataset_size:
#         ret, frame = cap.read()
#         cv2.imshow('frame', frame)
#         cv2.waitKey(25)
#         cv2.imwrite(os.path.join(DATA_DIR, str(j), '{}.jpg'.format(counter)), frame)

#         counter += 1

# cap.release()
# cv2.destroyAllWindows()


import os
import cv2

# Directory for saving images
DATA_DIR = './data'
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

number_of_classes = 38  # Number of sign language gestures
shutters = 10  # Number of distinct images to capture
dataset_size = 100  # Total images required per class
copies_per_shutter = dataset_size // shutters  # Each shutter is copied 10 times

cap = cv2.VideoCapture(0)

for j in range(number_of_classes):
    class_path = os.path.join(DATA_DIR, str(j))
    if not os.path.exists(class_path):
        os.makedirs(class_path)

    print(f'Collecting data for class {j}')

    # Wait for user readiness
    while True:
        ret, frame = cap.read()
        cv2.putText(frame, 'Ready? Press "Q" to start!', (100, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                    1.3, (0, 255, 0), 3, cv2.LINE_AA)
        cv2.imshow('frame', frame)
        if cv2.waitKey(25) == ord('q'):
            break

    # Capture 10 distinct images
    captured_images = []
    for i in range(shutters):
        ret, frame = cap.read()
        cv2.imshow('frame', frame)
        cv2.waitKey(200)  # Small delay for distinct frames
        img_path = os.path.join(class_path, f'shutter_{i}.jpg')
        cv2.imwrite(img_path, frame)
        captured_images.append(frame)

    # Duplicate each shutter image 10 times to reach 100 images
    counter = 0
    for i, img in enumerate(captured_images):
        for k in range(copies_per_shutter):
            img_copy_path = os.path.join(class_path, f'{counter}.jpg')
            cv2.imwrite(img_copy_path, img)
            counter += 1

cap.release()
cv2.destroyAllWindows()
print("Dataset collection complete!")
