### Add consumer offset topic manually ###

docker exec -it realtime-infra-kafka-1 \
/opt/kafka/bin/kafka-topics.sh \
--create \
--topic __consumer_offsets \
--bootstrap-server kafka:9092 \
--partitions 1 \
--replication-factor 1 \
--config cleanup.policy=compact

Follow the kafka setup in docker compose as is. 


CREATE CATALOG warehouse WITH (
   'type'='iceberg',
   'catalog-type'='rest',
   'uri'='http://iceberg:8181',
   'warehouse'='s3://iceberg/',
   's3.endpoint'='http://minio:9000',
   's3.access-key'='minioadmin',
   's3.secret-key'='minioadmin',
   's3.path-style-access'='true'
);


docker exec -it realtime-infra-flink-jobmanager-1 /opt/flink/bin/sql-client.sh

//USE THIS

> CREATE CATALOG warehouse WITH (
  'type' = 'iceberg',
  'catalog-impl' = 'org.apache.iceberg.rest.RESTCatalog',
  'uri' = 'http://iceberg:8181',
  'io-impl' = 'org.apache.iceberg.aws.s3.S3FileIO',
  's3.endpoint' = 'http://minio:9000',
  's3.access-key-id' = 'minioadmin',
  's3.secret-access-key' = 'minioadmin',
  's3.path-style-access' = 'true',
  'aws.region' = 'us-east-1'
);
> 
> CREATE TABLE emp (
  id INT,
  name STRING,
  salary DOUBLE
);
> 
> INSERT INTO emp VALUES
(1, 'Alice', 50000);
> 
> 
