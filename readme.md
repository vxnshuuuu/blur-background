# Blur Background using OpenCV

This project applies an automated background-blur effect to an image using **Python** and **OpenCV**.  
It detects the foreground subject (face) using a Haar Cascade classifier and selectively blurs the background while preserving the clarity of the detected subject.

---

## 📁 Project Files

| File | Description |
|------|-------------|
| `main.py` | Main script that loads an image, detects a face, and applies background blur. |
| `default_frontal_face.xml` | Haar Cascade classifier for frontal-face detection. |
| `venv/` | Python virtual environment (excluded from Git). |

---

## 🧰 Technologies Used

- **Python 3**
- **OpenCV (cv2)**
- **NumPy**
- Haar Cascade Face Detection

---

## 🚀 Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/vxnshuuuu/blur-background.git
cd blur-background
