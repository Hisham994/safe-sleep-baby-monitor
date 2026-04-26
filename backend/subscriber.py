import paho.mqtt.client as mqtt
from app import ThresholdChecker

BROKER = "broker.hivemq.com"
PORT   = 1883

TOPICS = [
    "safe-sleep-baby/light",
    "safe-sleep-baby/loudness",
    "safe-sleep-baby/temperature"
]
# keeps strike counts alive between messages
checker = ThresholdChecker()

# Runs automatically when connected and subscribes to all topics
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to broker!")
        for topic in TOPICS:
            client.subscribe(topic)
            print(f"Subscribed to: {topic}")
    else:
        print(f"Connection failed with code {rc}")

# Runs automatically on every incoming message
def on_message(client, userdata, msg):
    topic   = msg.topic
    payload = msg.payload.decode()
    print(f"Received -> Topic: {topic} | Payload: {payload}")
    # Pass to ThresholdChecker to parse and check against thresholds
    checker.check_thresholds(topic, payload)

# set up client and assign the two functions above
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

# reconnect if connection drops
client.reconnect_delay_set(min_delay=1, max_delay=10)

# connect to broker
client.connect(BROKER, PORT)
print("Subscriber running... waiting for data")

client.loop_forever(retry_first_connection=True) 