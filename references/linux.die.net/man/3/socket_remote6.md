---
title: "socket_remote6(3): remote IP address of socket - Linux man page"
source: "https://linux.die.net/man/3/socket_remote6"
---

# socket_remote6(3) - Linux man page

## Name

socket_remote6 - get remote IP address of socket

## Syntax

**#include <socket.h>**

int **socket_remote6** (int *s* ,char *ip* [16],uint16 * *port* ,uint32 * *scope_id* );

## Description

socket_remote6 returns the remote IPv6 address, port and scope ID for the UDP or TCP socket *s* and writes the IPv6 address to *ip* , the port to *port* and the scope ID to *scope_id* .

If *scope_id* is the null pointer, socket_remote6 will discard the scope ID.

If something goes wrong, socket_remote6 returns -1, setting errno appropriately.

## See Also

***[socket_accept6](https://linux.die.net/man/3/socket_accept6)** (3)* , ***[socket_local6](https://linux.die.net/man/3/socket_local6)** (3)*

## Referenced By

**[socket_connected](https://linux.die.net/man/3/socket_connected)** (3)