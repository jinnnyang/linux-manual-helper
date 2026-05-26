---
title: "tcplisten(1): general TCP/IP server - Linux man page"
source: "https://linux.die.net/man/1/tcplisten"
---

# tcplisten(1) - Linux man page

## Name

tcplisten - general TCP/IP server

## Synopsis

**tcplisten** [ **-irv** ] [ *localaddr* ] *port*

## Description

**tcplisten** waits for a TCP/IP connection on *port* . If a *localaddr* parameter is given, **tcplisten** will bind to that IP address. Otherwise **tcplisten** will accept connections to any of the local machines IP addresses. Data received from the client is printed on standard output, and data read from standard input is sent to the client. When end-of-file is reached on both standard input and the TCP/IP connection, **tcplisten** terminates.

## Options

**-i**

Terminate at end-of-file on standard input; don't wait for the client to close the connection.

**-r**

Terminate when the remote client closes the connection; don't wait for end-of-file on standard input.

**-v**

Verbose mode. Prints a message to standard error about the origins (host and port) of the client.

## See Also

**[tcpconnect](https://linux.die.net/man/1/tcpconnect)** (1), **[telnet](https://linux.die.net/man/1/telnet)** (1), **[mini-inetd](https://linux.die.net/man/1/mini-inetd)** (1), **[tcpbug](https://linux.die.net/man/1/tcpbug)** (1).

## Bugs

The names of the options are not yet finalized, and may change at a future release.