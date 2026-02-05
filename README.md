
In this milestone the producer consumer system from Milestone 1 was extended by adding an additional storage layer. 

In my design, a Pub/Sub sink connector is used to store events in the MySQL database. The same connector, topic and server from the previous parts of this milestone were re-used. In order to accomplish this, some changes were made to the original smartMeter.py code from the first milestone. 

The topic name was modified from smartMeter to smartMeterReadings (Which is the new topic that was created for this milestone). The dictionary was also modified to match the table of the SQL server that was created in this milestone (It was modified by adding an additional column for ID). 
