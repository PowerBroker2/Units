#include <Units.h>

void setup() {
  Serial.begin(115200);
}

void loop() {
  const double gyroDegPerSecond = 90.0;

  Serial.print("65 mph in km/h: ");
  Serial.println(MPH_TO_KPH(65.0), 3);
  Serial.print("1200 ft in m: ");
  Serial.println(FT_TO_M(1200.0), 3);
  Serial.print("Example gyro rate in rad/s: ");
  Serial.println(DEG_PER_S_TO_RAD_PER_S(gyroDegPerSecond), 6);
  delay(1000);
}
