---
title: "librabbitmq-tools(7): AMQP tools - Linux man page"
source: "https://linux.die.net/man/7/librabbitmq-tools"
---

# librabbitmq-tools(7) - Linux man page

## Name

librabbitmq-tools - Command line AMQP tools

## Description

A set of command line AMQP tools based on librabbitmq. This page describes common options and conventions used by all of the tools.

## Common Options

**-s** , **--server** = *hostname:port*

: The host name (or address) to connect to. Defaults to localhost. The port number may also be specified; if omitted, it defaults to the standard AMQP port number (5672).

**--vhost** = *vhost*
: The AMQP vhost to specify when connnecting. Defaults to /.

**--username** = *username*
: The username to authenticate to the AMQP server with. Defaults to guest.

**--password** = *password*
: The password to authenticate to the AMQP server with. Defaults to guest.

## See Also

**[amqp-publish](https://linux.die.net/man/1/amqp-publish)** (1), **[amqp-consume](https://linux.die.net/man/1/amqp-consume)** (1), **[amqp-get](https://linux.die.net/man/1/amqp-get)** (1)

## Author

**The RabbitMQ Team <[info@rabbitmq.com](mailto:info@rabbitmq.com)>**

## Referenced By

**[amqp-declare-queue](https://linux.die.net/man/1/amqp-declare-queue)** (1), **[amqp-delete-queue](https://linux.die.net/man/1/amqp-delete-queue)** (1)