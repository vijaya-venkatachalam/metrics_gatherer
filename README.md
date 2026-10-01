# metrics-gatherer
This app uses MQTT to get the best path (host, port) metrics (rtt) for reaching
"ponger" from "pinger".

The metrics-gatherer uses pub/sub mechanism to get metrics from pinger.
The pinger sends JSON data that's decoded by metrics-gatherer.

This app uses eclipse mosquitto broker. See topology below.

```
       mosquitto       ______ proxy1______
     /           \    |                   |
metrics-gathr     pinger               ponger
                      |                   |
                      ------- proxy2 ------
```

# To bring the containers up, run
docker compose up -d

# To bring the containers down, run
docker compose down
