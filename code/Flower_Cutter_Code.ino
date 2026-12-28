#include <Servo.h>

Servo cutterServo;  // Create servo object
const int SERVO_PIN = 9;

void setup() {
  Serial.begin(9600);          // Listen to USB Serial at 9600 baud
  cutterServo.attach(SERVO_PIN);
  cutterServo.write(0);        // Reset blade to home position (0 deg)
}

void loop() {
  if (Serial.available() > 0) {
    char command = Serial.read();

    if (command == 'H') {      // 'H' = Harvest command from Python
      cutterServo.write(90);   // Actuate cut (90 degrees)
      delay(1000);             // Hold for 1 second
      cutterServo.write(0);    // Return to home position
    }
  }
}
