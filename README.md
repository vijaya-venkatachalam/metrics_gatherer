# metrics-gatherer
This app uses MQTT to get the best path (host, port) and its rtt for reaching a server.
The metrics-gatherer is a subscriber while the pinger app is the metrics publisher.
The pinger sends JSON data that's decoded by the metrics-gatherer.

This app uses eclipse mosquitto broker.

          -                                                                           
                          +---------+                                                 
      +-------------------+proxy1   +--------------------+                           -
      |                   +---------+                    |                            
      |                                                  |                            
+-----+-----+                                      +-----+-----+                      
|           |                                      |           |                      
| pinger    |         -                            | ponger    |                      
|           |                                      |           |                      
+-----+-----+                                      +-----+-----+                      
      |                                                  |                            
      |                   +----------+                   |                            
      +-------------------+proxy2    +-------------------+                            
                          +----------+                                                

# To bring the containers up, run
docker compose up -d

# To bring the containers down, run
docker compose down
