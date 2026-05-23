#FROM tabulario/iceberg-rest:1.5.0
#
#USER root
#
## Add Iceberg AWS bundle (includes S3FileIO + AWS SDK)
#RUN mkdir -p /opt/iceberg/lib && \
#    curl -L -o /opt/iceberg/lib/iceberg-aws-bundle-1.5.0.jar \
#    https://repo1.maven.org/maven2/org/apache/iceberg/iceberg-aws-bundle/1.5.0/iceberg-aws-bundle-1.5.0.jar
#
#USER iceberg
#
#ENV CATALOG_WAREHOUSE=s3://iceberg/
#ENV AWS_ACCESS_KEY_ID=minioadmin
#ENV AWS_SECRET_ACCESS_KEY=minioadmin
#ENV AWS_REGION=us-east-1
#ENV S3_ENDPOINT=http://minio:9000
#ENV AWS_ENDPOINT_URL=http://minio:9000