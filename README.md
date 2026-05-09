# Facial Recognition for Crime Detection 🛡️🔍

A high-performance desktop application designed for law enforcement agencies to identify and track criminal activities through automated face recognition in real-time.

![Project Status](https://img.shields.io/badge/Status-Complete-green)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-orange)

## 📌 Project Overview

This system provides a comprehensive solution for criminal surveillance. By leveraging computer vision and the **Local Binary Patterns Histograms (LBPH)** algorithm, the application can detect faces from multiple sources, match them against a secure database, and log occurrences with millisecond precision.

### Key Features
*   **Criminal Registration**: Simplified workflow to enroll criminals with multi-angle face samples.
*   **Face Dataset Management**: Automated preprocessing including grayscale conversion and histogram equalization.
*   **Real-time Surveillance**: Instant recognition from live webcam feeds with a temporal stability buffer to eliminate false positives.
*   **Video/Image Analysis**: Analyze existing files to find matches and log timestamps.
*   **Stability Buffer**: Advanced voting mechanism to ensure recognition is consistent before triggering an alert.
*   **Secure Logging**: Automated occurrence logging in CSV format for later forensic analysis.

## 🛠️ Technology Stack
*   **Programming Language**: Python
*   **Computer Vision**: OpenCV (with Contrib modules)
*   **UI Framework**: Tkinter (Main Dashboard)
*   **Face Detection**: Haar Cascade Classifiers
*   **Recognition Algorithm**: LBPH (Local Binary Patterns Histograms)
*   **Data Science**: NumPy, Pandas, Pillow

## 🚀 Quick Start (One-Click Run)

To run the project on your local machine:

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/saad163/Facial-Recognition-for-Crime-Detection.git
    cd Facial-Recognition-for-Crime-Detection
    ```

2.  **Run the Project**:
    Double-click the **`run.bat`** file in the root directory. 
    *This will automatically detect the environment and start the dashboard without any manual commands.*

---

### Manual Setup (Advanced)
If you prefer manual execution:
1.  Create a virtual environment: `python -m venv venv`
2.  Install dependencies: `pip install -r requirements_clean.txt`
3.  Execute: `python home.py`

## 📖 How to Use

1.  **Registration**: Navigate to "Add Criminal Details", enter the profile info, and upload/capture at least 5 face samples.
2.  **Training**: The system automatically retrains the model whenever a surveillance mode is launched to include the newest data.
3.  **Surveillance**: Open "Real-time Surveillance".
    *   **Green Box**: Face detected but unknown.
    *   **Red Box**: Criminal identified. The profile will appear instantly in the right panel.

## 📂 Project Structure
```text
├── face_samples/          # Database of registered face samples
├── profile_pics/          # Identification photos for UI
├── img/                   # UI Assets and icons
├── facerec.py             # Core AI recognition logic
├── home.py                # Main GUI Dashboard
├── handler.py             # Data management (CSV interface)
├── run.bat                # One-click execution script
└── Criminal.csv           # Master database of criminal records
```

## 🔮 Future Improvements
*   Integration with deep learning models (FaceNet/ArcFace) for even higher accuracy.
*   Cloud-based database synchronization (PostgreSQL/MongoDB).
*   SMS/Email alerts for real-time criminal detection notifications.

---
Developed by [Saad](https://github.com/saad163)
