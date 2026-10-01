import socket
import time
from collections import deque
import threading
import paho.mqtt.client as mqtt
import json

def calculate_rtt(rtt_list):
    mean = 0
    total = 0
    for rtt in rtt_list:
        total = total + rtt

    if len(rtt_list):
        mean = total/len(rtt_list)
        return mean
    else:
        return 0xFFFFFFFF

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print(f"Connected to MQTT Broker")
    else:
        print(f"Failed to connect to broker, return code {reason_code}")
        client.failed_connect = True

def on_message(self, client, userdata, message):
    print(f"Received message: {str(message.payload.decode("utf-8"))}")

class MqttComm:
    def __init__(self, broker_host, broker_port, client_id, topic):
        self.host = broker_host
        self.port = broker_port
        self.topic = topic
        self.client_id = client_id

    def start(self):
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=self.client_id)
        self.client.username_pw_set(username="test1", password="testpasswd1")
        self.client.on_connect = on_connect
        self.client.on_message = on_message
        self.client.connect(self.host, self.port)
        self.client.loop_start()

    def send_metrics(self, host, port, rtt):
        msg = {}
        msg['proxy_host'] = host
        msg['proxy_port'] = port
        msg['rtt'] = rtt
        msg['timestamp'] = time.time()
        (rc, mid) = self.client.publish(self.topic, json.dumps(msg), qos=2)

class StatsGatherer:
    """Stats proxy class gets and stores the stats for a proxy"""
    def __init__(self, tcpaddr):
        self.host = tcpaddr[0]
        self.port = tcpaddr[1]
        self.rtt = deque([])
        self.mean = 0xFFFFFFFF
        print(f"Starting client to proxy {self.host}:{self.port}")
        self.client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def get_proxy_stats(self):
        while True:
            epoch_time = int(time.time())
            time_str = str(epoch_time)
            self.client.sendto(time_str.encode(), (self.host, self.port))
            data, addr = self.client.recvfrom(4096)
            time_str = data.decode()
            rtt = int(time.time()) - int(time_str)
            # Pop entries from the front when new data is received, LIFO
            if (len(self.rtt) > 5):
                item = self.rtt.popleft()
            self.rtt.append(rtt)
            self.mean = calculate_rtt(self.rtt)
            print(f"Path metrics via {self.host}:{self.port}, rtt = {self.mean}s")
            time.sleep(1)

    def start(self):
        """ Start gathering RTT metrics """
        self.timer = threading.Timer(1, self.get_proxy_stats)
        self.timer.start()

    def stop(self):
        self.timer.cancel()

class StatsClient:
    """ Get RTT stats by sending timestamp in an echo packet
    that the server (running at host, port) echoes back """
    def __init__(self, tcpaddr_list, broker_host, broker_port, mqtt_client_id, topic):
        self.proxy = []
        for tcpaddr_list in tcpaddr_list:
            proxy = StatsGatherer(tcpaddr_list)
            self.proxy.append(proxy)
        self.mqtt = MqttComm(broker_host, broker_port, mqtt_client_id, topic)
        self.mqtt.start()

    def dump_all_metrics(self):
        for proxy in self.proxy:
            print(f"proxy {proxy.host}:{proxy.port}, metrics = {proxy.mean}s")

    def find_best_path(self):
        while True:
            print("========== Metrics Report Start =============")
            self.dump_all_metrics()
            best_mean = 0xFFFFFFFF
            best_proxy = None
            for proxy in self.proxy:
                if best_mean >= proxy.mean:
                    best_proxy = proxy
                    best_mean = proxy.mean
            if best_proxy != None:
                print(f"Found best path {best_proxy.host}:{best_proxy.port}, metrics = {best_proxy.mean}s")
                self.mqtt.send_metrics(best_proxy.host, best_proxy.port, best_proxy.mean)
            else:
                print("Error finding best path")
            print("========== Metrics Report End =============")
            time.sleep(20)

    def start(self):
        for proxy in self.proxy:
            proxy.start()
        self.timer = threading.Timer(60, self.find_best_path)
        self.timer.start()

    def stop(self):
        for proxy in self.proxy:
            proxy.stop()
        self.timer.cancel()

if __name__ == "__main__":
    cl = StatsClient([("proxy1", 8080), ("proxy2", 8081)], "mosquitto", 1883, "pinger", "metrics")
    cl.start()
