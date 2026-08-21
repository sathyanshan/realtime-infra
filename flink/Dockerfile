FROM flink:1.18.1-scala_2.12

USER root

RUN wget -P /opt/flink/lib \
    https://repo1.maven.org/maven2/org/apache/flink/flink-connector-base/1.18.1/flink-connector-base-1.18.1.jar

# ------------------------
# Iceberg runtime
# ------------------------
RUN wget -P /opt/flink/lib \
  https://repo1.maven.org/maven2/org/apache/iceberg/iceberg-flink-runtime-1.18/1.5.0/iceberg-flink-runtime-1.18-1.5.0.jar

# ------------------------
# Hadoop (CORRECT WAY)
# ------------------------
RUN wget -P /opt/flink/lib \
  https://repo1.maven.org/maven2/org/apache/hadoop/hadoop-client-api/3.3.4/hadoop-client-api-3.3.4.jar && \
    wget -P /opt/flink/lib \
  https://repo1.maven.org/maven2/org/apache/hadoop/hadoop-client-runtime/3.3.4/hadoop-client-runtime-3.3.4.jar

# ------------------------
# S3 plugin
# ------------------------
RUN mkdir -p /opt/flink/plugins/s3 && \
    wget -P /opt/flink/plugins/s3 \
    https://repo1.maven.org/maven2/org/apache/flink/flink-s3-fs-hadoop/1.18.1/flink-s3-fs-hadoop-1.18.1.jar

# ------------------------
# S3A dependencies (REQUIRED)
# ------------------------
RUN wget -P /opt/flink/lib \
  https://repo1.maven.org/maven2/org/apache/hadoop/hadoop-aws/3.3.4/hadoop-aws-3.3.4.jar && \
    wget -P /opt/flink/lib \
  https://repo1.maven.org/maven2/com/amazonaws/aws-java-sdk-bundle/1.12.262/aws-java-sdk-bundle-1.12.262.jar

# ------------------------
# Iceberg AWS bundle (THIS FIXES YOUR ERROR)
# ------------------------
RUN wget -P /opt/flink/lib \
  https://repo1.maven.org/maven2/org/apache/iceberg/iceberg-aws-bundle/1.5.0/iceberg-aws-bundle-1.5.0.jar

# ------------------------
# Config
# ------------------------
COPY flink-conf.yaml /opt/flink/conf/flink-conf.yaml

USER flink
