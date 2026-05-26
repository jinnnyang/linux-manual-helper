---
title: "xpce-client(1): Contact XPCE server socket - Linux man page"
source: "https://linux.die.net/man/1/xpce-client"
---

# xpce-client(1) - Linux man page

## Name

xpce-client - Contact an XPCE server socket

## Synopsis

**xpce-client socket** [ **-b** ] **[** -c **command** ]

## Description

xpce-client is a small program to contact an ***[xpce](https://linux.die.net/man/1/xpce)** (1)* server socket and feed the xpce process commands. A generic server that provides the possibility to execute *Prolog* goals is available in the *library(pce_server).* This server may be started from xpce using the command

> **?-** pce_server(socket).

after which this server may be contacted using:

> % xpce-client socket  
> (pce) send(new(P, picture), open).  
> P = @717363  
> (pce) exit  
> %

### Options

**-b**
: Block until the xpce server closes the connection. Otherwise *xpce-client* exists as soon as it has send all requests to the server without waiting for response.

**-c** *command*
: Send *command* as a command to the server. Without this option, xpce-client will copy standard input to the server socket and copy any output from the socket to standard output.

## See Also

***[xpce](https://linux.die.net/man/1/xpce)** (1)* , ***[pl](https://linux.die.net/man/1/pl)** (1)*

## Copying

***xpce-client** (1)* is not copyrighted. You may use, copy and modify its sources and/or binaries as you like.

## Author

Jan Wielemaker, SWI, University of Amsterdam