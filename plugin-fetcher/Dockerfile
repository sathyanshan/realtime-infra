#FROM maven:3.9.9-eclipse-temurin-17
#
#ARG FLINK_VERSION=1.18.1
#ARG ICEBERG_VERSION=1.5.0
#
#WORKDIR /app
#
#ENTRYPOINT ["/bin/bash", "-c"]
#
#CMD "
#mkdir -p /plugins/s3 /plugins/iceberg &&
#
#mvn -q dependency:copy \
#  -Dartifact=org.apache.flink:flink-s3-fs-hadoop:${FLINK_VERSION} \
#  -DoutputDirectory=/plugins/s3 &&
#
#mvn -q dependency:copy \
#  -Dartifact=org.apache.iceberg:iceberg-flink-runtime-1.18:${ICEBERG_VERSION} \
#  -DoutputDirectory=/plugins/iceberg &&
#
#echo 'Plugins downloaded' && sleep 5
#"