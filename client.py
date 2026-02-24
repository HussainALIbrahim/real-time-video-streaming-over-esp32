import cv2, serial, time, base64, numpy as np
from collections import defaultdict

# === SET THIS: COM port for ESP32 #2 on Laptop B ===
SERIAL_PORT = "COM3"   # change to your COMx
BAUD = 115200

# Buffers to reassemble frames
parts = defaultdict(dict)    # parts[frame_id][idx] = bytes
counts = {}                  # counts[frame_id] = total_chunks
last_complete = -1           # last fully displayed frame id

def try_assemble(fid):
    # Return decoded frame (np.array) if complete; else None
    if fid not in counts: return None
    total = counts[fid]
    if len(parts[fid]) != total: return None
    # Concatenate in order
    data = b''.join(parts[fid][i] for i in range(total))
    # Decode JPEG
    arr = np.frombuffer(data, dtype=np.uint8)
    frame = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    # cleanup old
    del parts[fid]
    del counts[fid]
    return frame

def main():
    ser = serial.Serial(SERIAL_PORT, BAUD, timeout=0.1)
    time.sleep(2)

    print("Receiving video... press 'q' to quit.")
    buffer = b""
    while True:
        # read whatever is available
        chunk = ser.read(4096)
        if chunk:
            buffer += chunk
            # process complete lines
            while b'\n' in buffer:
                line, buffer = buffer.split(b'\n', 1)
                try:
                    s = line.decode('utf-8', errors='ignore')
                except:
                    continue
                if not s.startswith("F|"):
                    continue
                # F|frame|total|idx|b64
                try:
                    _, fid_str, total_str, idx_str, b64 = s.split("|", 4)
                    fid = int(fid_str)
                    total = int(total_str)
                    idx = int(idx_str)
                    raw = base64.b64decode(b64.encode('ascii'))
                except Exception:
                    continue

                counts[fid] = total
                parts[fid][idx] = raw

                frame = try_assemble(fid)
                if frame is not None:
                    cv2.imshow("Receiver (Laptop B)", frame)
                    if cv2.waitKey(1) & 0xFF == ord('q'):
                        ser.close()
                        cv2.destroyAllWindows()
                        return

        # quit gracefully
        if cv2.waitKey(1) & 0xFF == ord('q'):
            ser.close()
            cv2.destroyAllWindows()
            return

if __name__ == "__main__":
    main()