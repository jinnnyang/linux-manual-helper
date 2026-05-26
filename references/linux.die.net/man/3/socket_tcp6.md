---
title: socket_tcp6(3) - Linux man page
source: "https://linux.die.net/man/3/socket_tcp6"
---

# socket_tcp6(3) - Linux man page

## Name

socket_tcp6 - create a non-blocking IPv6 TCP/IP stream socket

## Syntax

**#include <socket.h>**

int **socket_tcp6** ();

## Description

socket_tcp6 creates a non-blocking IPv6 TCP/IP stream socket and returns a file descriptor pointing to that socket. If something goes wrong, socket_tcp6 returns -1, setting errno appropriately, without allocating any resources.

## Example

#include <socket.h>

int *s* ;  
char *ip* [16];  
uint16 *p* ;

*s* = socket_tcp6();  
socket_bind6(s,ip,p);  
socket_connect6(s,ip,p,0);

## See Also

***[socket_bind4](https://linux.die.net/man/3/socket_bind4)** (3)* , ***[socket_bind6](https://linux.die.net/man/3/socket_bind6)** (3)*

## Referenced By

**[socket_tcp6b](https://linux.die.net/man/3/socket_tcp6b)** (3)