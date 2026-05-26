---
title: "pdns_server(8): PowerDNS nameserver - Linux man page"
source: "https://linux.die.net/man/8/pdns_server"
---

# pdns_server(8) - Linux man page

## Name

pdns_control - The PowerDNS nameserver

## Synopsis

**pdns_server [options]**

## Description

## **Options**

**--daemon= *yes|no***
: Indicate if the server should run in the background as a real daemon, or in the foreground.

**--guardian= *yes|no***
: Run **pdns_server** inside a guardian. This guardian monitors the performance of the inner **pdns_server** instance. It is also this guardian that **pdns_control** talks to.

**--control-console**
: Run the server in a special monitor mode. This enables detailed logging and exposes the raw control socket.

**--loglevel= *<level>***
: Set the logging level.

## Files

*<socket>*
: Control socket used to communicate with **pdns_server** .

## See Also

***[pdns_control](https://linux.die.net/man/8/pdns_control)** (8)*

## Referenced By

**[zone2sql](https://linux.die.net/man/8/zone2sql)** (8)