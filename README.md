# 📸 Foto KitaBlur

Aplikasi kamera real-time yang secara otomatis mem-blur layar saat mendeteksi gerakan tangan **peace sign (V-sign)** menggunakan MediaPipe Gesture Recognizer.

## ✨ Fitur

- Deteksi gerakan tangan secara real-time menggunakan MediaPipe
- Efek Gaussian Blur otomatis saat peace sign terdeteksi
- Tampilan selfie-view (mirror)

## 🛠️ Teknologi

- **Python** + **OpenCV** — Pengolahan video real-time
- **MediaPipe** — Gesture Recognition (model `gesture_recognizer.task`)

## 🚀 Cara Menjalankan

1. **Clone repository:**
   ```bash
   git clone https://github.com/Hendrii-Wijaya/foto-kitablur.git
   cd foto-kitablur
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi:**
   ```bash
   python main.py
   ```

4. **Tekan `q`** pada keyboard untuk keluar.

## 📋 Requirements

- Python 3.8+
- Webcam / Kamera

## 📄 Lisensi

MIT License
