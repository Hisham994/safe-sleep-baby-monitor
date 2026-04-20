// void setup() {
//     Serial.begin(115200);
//     Serial.println("Firmware starting...");
//     Serial.println("Release Message: <not set>");
//     Serial.println("Last Updated: <not set>");
//   }
  
//   void loop() {
//     delay(3000);
//   }

void setup() {
  Serial.begin(9600);
  while(!Serial); 
  pinMode(WIO_LIGHT, INPUT);
}

void loop() {
  int light = analogRead(WIO_LIGHT);
  // We use a "Key:Value" format so Python can easily split the data
  Serial.print("LIGHT:"); 
  Serial.println(light); 
  delay(5000); 
}
