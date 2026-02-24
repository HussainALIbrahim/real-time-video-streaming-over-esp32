# 📡 Real-Time Video Streaming over ESP32

This project implements a **real-time video streaming system** using:

- 🎥 OpenCV (video capture)
- 🧠 Python (encoding & decoding)
- 📡 ESP32 (data transmission)
- 🔗 Serial / mesh communication

The system transmits live video from one device to another using **chunked transmission and frame reconstruction**.

---

## 🚀 System Overview

The system is composed of two main components:

### 🎥 Sender (Laptop A)
- Captures video from webcam
- Compresses frames using JPEG
- Splits frames into chunks
- Encodes chunks using Base64
- Sends data via ESP32

---

### 📺 Receiver (Laptop B)
- Receives chunked data
- Reassembles frames
- Decodes JPEG images
- Displays video in real time

---

## ⚙️ How It Works

### 1️⃣ Frame Capture
- Video is captured using OpenCV

### 2️⃣ Compression
- Frames are compressed using JPEG
- Resolution is reduced (160x120) for efficiency

### 3️⃣ Chunking
- Each frame is split into small chunks

### 4️⃣ Encoding
- Each chunk is encoded using Base64

### 5️⃣ Transmission
- Data is sent through ESP32 via serial

### 6️⃣ Reconstruction
- Receiver:
  - Collects chunks
  - Reorders them
  - Reconstructs full frame

### 7️⃣ Display
- Frames are decoded and displayed

---

## 📁 Project Files

- `server.py` → Video sender (webcam → ESP32)
- `client.py` → Video receiver (ESP32 → screen)
- `client.ino` → ESP32 receiver code
- `sketch_server.ino` → ESP32 sender code

---

## 🧠 Key Concepts Demonstrated

- Real-time systems
- Data streaming
- Image compression (JPEG)
- Base64 encoding
- Packet chunking & reassembly
- Embedded systems (ESP32)
- Computer vision (OpenCV)

---

## 🛠️ Requirements

### Python
```
pip install opencv-python pyserial numpy
```

---

### Hardware
- 2× ESP32 boards
- 2× laptops (or PCs)
- USB cables

---

## ⚙️ Setup

### 1️⃣ Flash ESP32 devices
- Upload:
  - `sketch_server.ino` → ESP32 #1
  - `client.ino` → ESP32 #2

---

### 2️⃣ Connect devices
- ESP32 #1 → Laptop A (sender)
- ESP32 #2 → Laptop B (receiver)

---

### 3️⃣ Configure COM ports

Edit in:

#### server.py
```
SERIAL_PORT = "COM4"
```

#### client.py
```
SERIAL_PORT = "COM3"
```

---

## ▶️ Running the System

### On Laptop A (Sender)
```
python server.py
```

### On Laptop B (Receiver)
```
python client.py
```

---

## 📊 Data Format

Each transmitted packet:

```
F|frame_id|total_chunks|chunk_index|base64_data
```

---

## ⚠️ Limitations

- Low resolution (for performance)
- Depends on serial bandwidth
- Frame drops may occur
- Latency due to chunking & encoding

---

## 🔥 Why This Project Is Strong

This project demonstrates:

- Real-time video processing
- Embedded communication systems
- Network-like streaming over constrained channels
- End-to-end system design

👉 It combines **software + hardware + networking**

---

## 👤 Author

Hussain Alibrahim

---

## 💡 Notes

- Performance can be improved using:
  - Lower JPEG quality
  - Faster communication protocol
- Can be extended to:
  - WiFi streaming
  - Mesh networks
  - AI-based vision processing
