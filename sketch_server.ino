#include <painlessMesh.h>

#define MESH_PREFIX     "ESP32-MESH"
#define MESH_PASSWORD   "12345678"
#define MESH_PORT       5555

painlessMesh mesh;

void setup() {
  Serial.begin(115200);
  mesh.setDebugMsgTypes(ERROR | STARTUP | CONNECTION);
  mesh.init(MESH_PREFIX, MESH_PASSWORD, MESH_PORT);
}

void loop() {
  mesh.update();

  // Read one full line from Laptop A and send over mesh
  if (Serial.available()) {
    String line = Serial.readStringUntil('\n'); // each line = one chunk
    if (line.length() > 0) {
      // Optional: mark origin so receiver can filter if needed
      // line = "SRC=USB;" + line;
      mesh.sendBroadcast(line);
    }
  }
}
