from metrics.client import MetricsClient

mqtt_sub = MetricsClient("mosquitto", 1883, "myclient", "metrics")
mqtt_sub.connect_mqtt()
