#include <painlessMesh.h>

#define MESH_PREFIX     "ESP32-MESH"
#define MESH_PASSWORD   "12345678"
#define MESH_PORT       5555

painlessMesh mesh;

void receivedCallback(uint32_t from, String &msg) {
  // Forward everything we get from mesh to Laptop B via Serial (one line per chunk)
  Serial.println(msg);
}

void setup() {
  Serial.begin(115200);
  mesh.setDebugMsgTypes(ERROR | STARTUP | CONNECTION);
  mesh.init(MESH_PREFIX, MESH_PASSWORD, MESH_PORT);
  mesh.onReceive(receivedCallback);
}

void loop() {
  mesh.update();
}