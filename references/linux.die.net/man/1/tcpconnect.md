---
title: "tcpconnect(1): general TCP/IP client - Linux man page"
source: "https://linux.die.net/man/1/tcpconnect"
---

# tcpconnect(1) - Linux man page

## Name

tcpconnect - general TCP/IP client

## Synopsis

**tcpconnect** [ **-irv** ] [ **-l** *localaddr* ] *host port*

## Description

**tcpconnect** creates a TCP/IP connection to a server running on the machine *host* , listening to port *port* . It then reads standard input and sends to the remote server, and data received from the server is printed to standard output. When end-of-file is reached on both standard input and the TCP/IP connection, **tcpconnect** terminates.

## Options

**-i**

Terminate at end-of-file on standard input; don't wait for the server to close the connection.

**-r**

Terminate when the remote server closes the connection; don't wait for end-of-file on standard input.

**-v**

Verbose mode. Prints a message to standard error when the connection has been established.
**-l** *addr* **:** *port*
: Bind the local end-point of the connection to IP address *addr* , TCP port *port* . Either the IP address or the port, but not both, may be left out, meaning that the operating system gets to choose that part by itself.

## See Also

**[tcplisten](https://linux.die.net/man/1/tcplisten)** (1), **[telnet](https://linux.die.net/man/1/telnet)** (1), **[tcpbug](https://linux.die.net/man/1/tcpbug)** (1).

## Bugs

The names of the options are not yet finalized, and may change at a future release.

## Referenced By

**[mini-inetd](https://linux.die.net/man/1/mini-inetd)** (1)