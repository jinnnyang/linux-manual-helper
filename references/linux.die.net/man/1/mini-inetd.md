---
title: mini-inetd(1) - Linux man page
source: "https://linux.die.net/man/1/mini-inetd"
---

# mini-inetd(1) - Linux man page

## Name

mini-inetd - small TCP/IP connection dispatcher

## Synopsis

**mini-inetd** [ **-d** ] [ **-m** *maxconnections* ] [ *localaddr* **:** ] *port program* [ *argv0 argv1* ...]

## Description

**mini-inetd** listens for TCP/IP connections on *port* . For each connection, *program* is started with standard input and standard output connected to the socket. If *localaddr* is given, mini-inetd only listens for connections on the interface specified by that hostname or IP address, otherwise, it listens to all IP interfaces on the machine.

## Options

**-d**

Debug...
**-m** *maxconnections*
: Exit after *maxconnections* connections has been handled.

## See Also

**[tcpconnect](https://linux.die.net/man/1/tcpconnect)** (1), **[tcplisten](https://linux.die.net/man/1/tcplisten)** (1), **inetd** (1m).

## Bugs

The names of the options are not yet finalized, and may change at a future release.