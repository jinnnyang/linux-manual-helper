---
title: socket_bind4(3) - Linux man page
source: "https://linux.die.net/man/3/socket_bind4"
---

# socket_bind4(3) - Linux man page

## Name

socket_bind4 - set the local IP address and port of a socket

## Syntax

**#include <socket.h>**

int **socket_bind4** (int *s* ,char *ip* [4],uint16 *port* );

## Description

socket_bind4 sets the local IP address and TCP/UDP port of a TCP/UDP socket *s* to *ip* and *port* respectively.

If the IP address is 0.0.0.0, the operating system chooses a local IP address. If *port* is 0, the operating system chooses a port.

Normally socket_bind4 returns 0. If anything goes wrong, socket_bind4 returns -1, setting errno appropriately.

## Example

#include <socket.h>

int *s* ;  
char *ip* [4];  
uint16 *p* ;

*s* = socket_tcp4();  
socket_bind4(s,ip,p);  
socket_connect4(s,ip,p);

## See Also

***[socket_bind6](https://linux.die.net/man/3/socket_bind6)** (3)*

## Referenced By

**[socket_tcp4](https://linux.die.net/man/3/socket_tcp4)** (3), **[socket_tcp4b](https://linux.die.net/man/3/socket_tcp4b)** (3), **[socket_tcp6](https://linux.die.net/man/3/socket_tcp6)** (3), **[socket_tcp6b](https://linux.die.net/man/3/socket_tcp6b)** (3), **[socket_udp4](https://linux.die.net/man/3/socket_udp4)** (3), **[socket_udp6](https://linux.die.net/man/3/socket_udp6)** (3)