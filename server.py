import cv2, serial, time, base64, math

# === SET THIS: COM port for ESP32 #1 on Laptop A ===
SERIAL_PORT = "COM4"   # change to your COMx
BAUD = 115200

# Chunking parameters
RAW_CHUNK = 700  # bytes per raw chunk before base64 (safe for mesh)
FRAME_W, FRAME_H = 160, 120       # keep small
JPEG_QUALITY = 40                  # 20–50 is OK; lower = smaller/faster

def encode_jpeg(frame, quality=40):
    encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), quality]
    ok, buf = cv2.imencode('.jpg', frame, encode_param)
    if not ok:
        raise RuntimeError("JPEG encode failed")
    return buf.tobytes()

def chunks(data, size):
    for i in range(0, len(data), size):
        yield data[i:i+size]

def main():
    ser = serial.Serial(SERIAL_PORT, BAUD, timeout=0)
    time.sleep(2)  # allow ESP32 to reset
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open webcam.")
        return

    frame_id = 0
    print("Sending video... press 'q' to quit.")
    while True:
        ret, frame = cap.read()
        if not ret: break
        frame_small = cv2.resize(frame, (FRAME_W, FRAME_H))

        # Encode to JPEG
        jpg = encode_jpeg(frame_small, JPEG_QUALITY)

        # Split into raw chunks and send
        raw_parts = list(chunks(jpg, RAW_CHUNK))
        total = len(raw_parts)

        for idx, part in enumerate(raw_parts):
            b64 = base64.b64encode(part).decode('ascii')
            line = f"F|{frame_id}|{total}|{idx}|{b64}\n"
            ser.write(line.encode('utf-8'))
            # tiny pacing helps mesh
            time.sleep(0.001)

        # local preview
        cv2.imshow("Sender (Laptop A)", frame_small)
        frame_id = (frame_id + 1) % 1_000_000

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    ser.close()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
