#include <rpcWiFi.h>
#include <PubSubClient.h>
#include <DHT.h>

const char* WIFI_SSID      = "LCtest"; //name of your WIFI
const char* WIFI_PASSWORD  = "test123456"; //password of WIFI
const char* MQTT_BROKER    = "broker.hivemq.com";
const int   MQTT_PORT      = 1883;
const char* CLIENT_ID      = "wio-terminal-multi-sensor";

//define topics
const char* TOPIC_LIGHT    = "safe-sleep-baby/light";
const char* TOPIC_LOUDNESS = "safe-sleep-baby/loudness";
const char* TOPIC_TEMP     = "safe-sleep-baby/temperature";


//define the intervals
const unsigned long INTERVAL_LIGHT    = 5000;
const unsigned long INTERVAL_LOUDNESS = 5000;
const unsigned long INTERVAL_TEMP     = 10000;

unsigned long lastLight = 0;
unsigned long lastLoudness = 0;
unsigned long lastTemp = 0;

// DHT11 connects to D0 on the back of Wio
#define DHT_PIN D0
#define DHT_TYPE DHT11
DHT dht(DHT_PIN, DHT_TYPE);

WiFiClient wifiClient;
PubSubClient mqttClient(wifiClient);

void connectWiFi() {
  Serial.print("Connecting to WiFi...");
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("WiFi connected!");
}

void connectMQTT() {
  mqttClient.setServer(MQTT_BROKER, MQTT_PORT);
  while (!mqttClient.connected()) {
    if (mqttClient.connect(CLIENT_ID)) {
      Serial.println("MQTT connected!");
    } else {
      Serial.println("failed, retrying...");
      delay(3000);
    }
  }
}

void setup() {
  Serial.begin(9600);
  while (!Serial);

  pinMode(WIO_LIGHT, INPUT); // built-in light sensor
  pinMode(A1, INPUT);   // loudness sensor connects to the Grove port on the right
  dht.begin();
  delay(2000);

  connectWiFi();
  connectMQTT();
}

void loop() {
  if (!mqttClient.connected()) {
    connectMQTT();
  }
  mqttClient.loop();

  unsigned long now = millis();

  // convert light data into lux and publish
  if (now - lastLight >= INTERVAL_LIGHT) {
    lastLight = now;

    int rawLight = analogRead(WIO_LIGHT);
    float lux = map(rawLight, 0, 1023, 0, 1000);

    String payload = "LIGHT:" + String(lux) + "lux";
    mqttClient.publish(TOPIC_LIGHT, payload.c_str());
    Serial.println("Published: " + payload);
  }

  // convert loudness data into db and publish
  if (now - lastLoudness >= INTERVAL_LOUDNESS) {
    lastLoudness = now;

    int rawSound = analogRead(A1);
    float db = map(rawSound, 0, 1023, 30, 90);

    String payload = "LOUDNESS:" + String(db) + "dB";
    mqttClient.publish(TOPIC_LOUDNESS, payload.c_str());
    Serial.println("Published: " + payload);
  }

  // publish temperature data
  if (now - lastTemp >= INTERVAL_TEMP) {
    lastTemp = now;

    float temp = dht.readTemperature();

    if (!isnan(temp)) {
      String tempPayload = "TEMP:" + String(temp) + "C";

      mqttClient.publish(TOPIC_TEMP, tempPayload.c_str());

      Serial.println("Published: " + tempPayload);
    } else {
      Serial.println("DHT11 read failed!");
    }
  }
}