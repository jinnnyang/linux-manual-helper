---
title: "socket_mcleave6(3): leave multicast group - Linux man page"
source: "https://linux.die.net/man/3/socket_mcleave6"
---

# socket_mcleave6(3) - Linux man page

## Name

socket_mcleave6 - leave a multicast group

## Syntax

**#include <socket.h>**

int **socket_mcleave6** (int *s* , const char *groupip* [16]);

## Description

socket_mcleave6 leaves the IPv6 multicast group *groupip* .

If something goes wrong, socket_mcleave6 returns -1, setting errno appropriately.

## See Also

***[socket_mcjoin6](https://linux.die.net/man/3/socket_mcjoin6)** (3)* , ***[socket_mcleave4](https://linux.die.net/man/3/socket_mcleave4)** (3)* , ***[socket_getifidx](https://linux.die.net/man/3/socket_getifidx)** (3)*

## Referenced By

**[socket_mcloop6](https://linux.die.net/man/3/socket_mcloop6)** (3)