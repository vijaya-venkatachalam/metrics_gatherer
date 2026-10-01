import paho.mqtt.client as mqtt
import json

# check connection with broker
def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print(f"Connected to MQTT Broker")
        client.subscribe("metrics")
    else:
        print(f"Failed to connect to broker, return code {reason_code}")
        client.failed_connect = True

def on_message(client, userdata, message):
    print(f"Received message: {json.loads(message.payload)}")

class MetricsClient:
    def __init__(self, host, port, client_id, topic):
        self.host = host
        self.port = port
        self.topic = topic
        self.id = client_id

    def connect_mqtt(self):
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.client.username_pw_set(username="test1", password="testpasswd1")
        self.client.on_connect = on_connect
        self.client.on_message = on_message
        self.client.connect(self.host, self.port)
        self.client.loop_forever()

if __name__ == "__main__":
    mqtt_sub = MetricsClient("mosquitto", 1883, "myclient", "metrics")
    mqtt_sub.connect_mqtt()
        


