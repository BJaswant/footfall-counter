# 🧠 Footfall Counter Using Computer Vision

## 📌 Project Overview
This project is part of my **AI Virtual Internship**, where I developed an **AI-powered footfall counter** using **Computer Vision** and **YOLOv8** object detection.  
The system detects people in a video and counts the number of **entries** and **exits** as they cross a virtual line.

---

## 🎯 Objective
To build a computer vision model that:
- Detects people using object detection.
- Tracks their movement across frames.
- Counts how many people enter or exit a given area.

---

## 🧰 Tools & Technologies
- **Python 3.11**
- **OpenCV**
- **Ultralytics YOLOv8**
- **NumPy**
- **VS Code / PowerShell**

---

## ⚙️ How It Works
1. Load the YOLOv8 model (`yolov8n.pt`).
2. Capture frames from the input video.
3. Detect all “person” objects.
4. Track their centers and compare across frames.
5. Draw a counting line.
6. Increment **entry** or **exit** counts when people cross the line.
7. Display and save the processed output video.

---

## 🧩 Steps to Run the Project
1. **Install dependencies**
   ```bash
   pip install ultralytics opencv-python numpy
   ```
2. **Place the following files in the same folder:**
   - `footfall_counter.py`
   - `yolov8n.pt`
   - Your input video (e.g., `6387-191695740.mp4`)

3. **Run the script**
   ```bash
   python footfall_counter.py
   ```

4. The processed video will be saved as:
   ```
   output.avi
   ```

---

## 📊 Results
| Metric | Value |
|---------|--------|
| Entries | **12** |
| Exits   | **5** |
| Output  | `output.avi` |

---

## 🖼️ Sample Output
![Footfall Counter Screenshot](Screenshot%202025-11-03%20143940.png)

---

## 🧠 Conclusion
The system successfully identifies and counts people crossing a designated line using YOLOv8 and OpenCV.  
It can be used in malls, offices, and public areas to monitor visitor flow efficiently.

---

## 👤 Author
**Jaswant B**  
*MCA 2nd Year*  
AI Virtual Internship – November 2025  
