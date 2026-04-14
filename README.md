# Kafka test project




## Upstream API

https://developers.binance.com/docs/binance-spot-api-docs/web-socket-streams#reference-price-streams

## Websocket reading

https://websocket-client.readthedocs.io/en/latest/examples.html

## Kafka

Running Kafka in #

## Connector setup

CURL command to initialize connector

[SF_KAFKA_CONNECTOR] Detail: Snowflake URL format: 'https://<account_name>.<region_name>.snowflakecomputing.com:443', 'https://' and ':443' are optional.

# Setup

## Create Snowflake account

Create a Snowflake account, e.g. a 30 day trial account.

## Configure project

Copy this repo's `env_template` file to `.env` and copy the required information from the Snowflake "[Account details](https://docs.snowflake.com/en/user-guide/gen-conn-config)":


- SNOWFLAKE_CONNECTIONS_DEFAULT_PASSWORD: your login password for that user


## Create private and public keys

We need to generate private and public keys to create the Kafka Snowflake connector, see Snowflake docs: https://docs.snowflake.com/en/user-guide/kafka-connector-install#using-key-pair-authentication-key-rotation

> [!IMPORTANT]
> The files must be located in the `./keys` subdirectory, since the Kafka Snowflake connector initialization container makes use of them.


```
openssl genrsa -out ./keys/rsa_key.pem 2048

openssl genrsa 2048 | openssl pkcs8 -topk8 -v2 aes256 -inform PEM -out ./keys/rsa_key.p8

openssl rsa -in ./keys/rsa_key.p8 -pubout -out ./keys/rsa_key.pub
```

As described in the Snowflake docs, assign the public key to the your Snowflake user, e.g. in the Snowflake workspace or using the CLI (see below):

```
ALTER USER acidmule SET RSA_PUBLIC_KEY='MIIBIjANBgkq...'
```

Verify that the `RSA_PUBLIC_KEY` value is set correctly, e.g. using the CLI:

```
env $(xargs < .env.snowflake_cli) snow --config-file ./snowflake_config.toml sql -q "DESCRIBE USER acidmule;
```

## [Optional] Install Snowflake CLI

...