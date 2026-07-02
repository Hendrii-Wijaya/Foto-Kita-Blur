import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# Inisialisasi MediaPipe Gesture Recognizer
base_options = python.BaseOptions(model_asset_path='gesture_recognizer.task')
options = vision.GestureRecognizerOptions(
    base_options=base_options,
    min_hand_detection_confidence=0.2,
    min_hand_presence_confidence=0.2,
    min_tracking_confidence=0.2
)
recognizer = vision.GestureRecognizer.create_from_options(options)

# Inisialisasi Kamera
cap = cv2.VideoCapture(0)

print("Tekan 'q' pada keyboard untuk keluar dari aplikasi.")

while cap.isOpened():
    success, image = cap.read()
    if not success:
        print("Mengabaikan frame kamera kosong.")
        continue

    # Balik gambar secara horizontal untuk selfie-view display
    image = cv2.flip(image, 1)
    
    # MediaPipe membutuhkan format RGB
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # Buat objek mp.Image
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_image)

    # Lakukan pengenalan gestur
    recognition_result = recognizer.recognize(mp_image)

    peace_detected = False

    # Periksa apakah ada gestur yang terdeteksi
    if recognition_result.gestures:
        # Ambil gestur yang paling mungkin dari tangan pertama yang terdeteksi
        top_gesture = recognition_result.gestures[0][0]
        
        # 'Victory' adalah nama kelas untuk gerakan tangan peace (V-sign) di model bawaan MediaPipe
        if top_gesture.category_name == 'Victory':
            peace_detected = True

    # Jika gerakan peace terdeteksi, berikan efek blur
    if peace_detected:
        # Gunakan GaussianBlur dengan kernel besar untuk efek blur yang jelas
        image = cv2.GaussianBlur(image, (99, 99), 30)

    # Tampilkan video
    cv2.imshow('Kamera Blur', image)

    # Keluar jika tombol 'q' ditekan
    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
