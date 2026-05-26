---
title: "amqp-get(1): message from queue on AMQP server - Linux man page"
source: "https://linux.die.net/man/1/amqp-get"
---

# amqp-get(1) - Linux man page

## Name

amqp-get - Get a message from a queue on an AMQP server

## Synopsis

**amqp-get** [ *OPTION* ...] {-q *queue name* }

## Description

**amqp-get** attempts to consume a single message from a queue on an AMQP server, and exits. Unless the queue was empty, the body of the resulting message is sent to standard output.

## Options

**-q** , **--queue** = *queue name*

: The name of the queue to consume messages from.

## Exit Status

If the queue is not empty, and a message is successfully retrieved, the exit status is 0. If an error occurs, the exit status is 1. If the queue is found to be empty, the exit status is 2.

## Examples

Get a message from the queue "myqueue", and display its body on standard output:

: 
  ```
  $  amqp-get -q myqueue
  ```

## See Also

**[librabbitmq-tools](https://linux.die.net/man/7/librabbitmq-tools)** (7) describes connection-related options common to all the RabbitMQ C Client tools.

## Author

**The RabbitMQ Team <[info@rabbitmq.com](mailto:info@rabbitmq.com)>**