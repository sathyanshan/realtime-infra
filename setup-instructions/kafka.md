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
>   'type'='iceberg',
>   'catalog-type'='rest',
>   'uri'='http://iceberg:8181',
>   'warehouse'='s3://iceberg/',
>   's3.endpoint'='http://minio:9000',
>   's3.access-key'='minioadmin',
>   's3.secret-key'='minioadmin',
>   's3.path-style-access'='true'
> );
