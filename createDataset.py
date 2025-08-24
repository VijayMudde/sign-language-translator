import os
import pickle
import cv2
import mediapipe as mp
import warnings

warnings.filterwarnings("ignore", category=UserWarning)

# Set dataset directory (all images are inside this folder)
DATA_DIR = './data'  # Make sure this matches the extracted folder

EXPECTED_FEATURES = 42  # 21 landmarks × 2 coordinates

# Initialize Mediapipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=True, min_detection_confidence=0.3)

data = []
labels = []

# Process each image in the `data` folder
for img_path in sorted(os.listdir(DATA_DIR)):  # Sort to maintain consistency
    img_full_path = os.path.join(DATA_DIR, img_path)
    
    if not os.path.isfile(img_full_path):  # Skip non-image files
        continue

    # Read image
    img = cv2.imread(img_full_path)
    if img is None:
        print(f"Warning: Could not read {img_full_path}")
        continue

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Process with Mediapipe
    results = hands.process(img_rgb)
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            x_ = []
            y_ = []
            data_aux = []

            for landmark in hand_landmarks.landmark:
                x_.append(landmark.x)
                y_.append(landmark.y)

            for landmark in hand_landmarks.landmark:
                data_aux.append(landmark.x - min(x_))
                data_aux.append(landmark.y - min(y_))

            # Store only complete samples
            if len(data_aux) == EXPECTED_FEATURES:
                data.append(data_aux)
                labels.append(img_path)  # Use filename as label (adjust as needed)
            else:
                print(f"Skipped {img_full_path}: incomplete data ({len(data_aux)} features)")

# Save dataset as a pickle file
with open('data.pickle', 'wb') as f:
    pickle.dump({'data': data, 'labels': labels}, f)

print(f"Dataset saved! Total samples: {len(data)}")
