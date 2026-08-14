Schema

{
  "schemaName": "emp",
  "primaryKeyColumns": [
    "emp_id"
  ],
  "dimensionFieldSpecs": [
    {
      "name": "emp_id",
      "dataType": "INT"
    },
    {
      "name": "name",
      "dataType": "STRING"
    },
    {
      "name": "dept",
      "dataType": "STRING"
    }
  ],
  "metricFieldSpecs": [
    {
      "name": "salary",
      "dataType": "DOUBLE"
    },
    {
      "name": "risk_amount",
      "dataType": "DOUBLE"
    }
  ],
  "dateTimeFieldSpecs": [
    {
      "name": "event_time",
      "dataType": "LONG",
      "format": "1:MILLISECONDS:EPOCH",
      "granularity": "1:MILLISECONDS"
    }
  ]
}

Tables

{
  "tableName": "emp",
  "tableType": "REALTIME",
  "segmentsConfig": {
    "timeColumnName": "event_time",
    "timeType": "MILLISECONDS",
    "replication": "1"
  },
  "tenants": {
    "broker": "DefaultTenant",
    "server": "DefaultTenant"
  },
  "tableIndexConfig": {
    "loadMode": "MMAP",
    "nullHandlingEnabled": true
  },
  "routing": {
    "instanceSelectorType": "strictReplicaGroup"
  },
  "ingestionConfig": {
    "streamIngestionConfig": {
      "streamConfigMaps": [
        {
          "streamType": "kafka",
          "stream.kafka.topic.name": "emp",
          "stream.kafka.broker.list": "kafka:9092",
          "stream.kafka.consumer.factory.class.name": "org.apache.pinot.plugin.stream.kafka30.KafkaConsumerFactory",
          "stream.kafka.decoder.class.name": "org.apache.pinot.plugin.inputformat.json.JSONMessageDecoder",
          "stream.kafka.consumer.prop.auto.offset.reset": "smallest"
        }
      ]
    }
  },
  "upsertConfig": {
    "mode": "PARTIAL",
    "defaultPartialUpsertStrategy": "OVERWRITE",
    "partialUpsertStrategies": {
      "risk_amount": "OVERWRITE"
    }
  },
  "metadata": {
    "customConfigs": {}
  }
}