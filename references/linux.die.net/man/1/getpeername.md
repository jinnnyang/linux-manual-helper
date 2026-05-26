---
title: "getpeername(1): name of connected TCP/IP peer - Linux man page"
source: "https://linux.die.net/man/1/getpeername"
---

# getpeername(1) - Linux man page

## Name

getpeername - get name of connected TCP/IP peer

## Synopsis

**getpeername** [ **-n** ] [ **-p** *protocol* ]

## Description

**getpeername** prints the IP address and service name (port number) of the remote peer connected to standard input. The IP address and the service name are printed on the same line, separated by one space.

## Options

**-n**

Don't translate IP addresses and port numbers to names.
**-p** *protocol*
: Force getpeername to use *protocol* as the protocol when translating port numbers to service names. *Protocol* can be **tcp** and **udp** . Normally, getpeername automatically determines what type of socket it is connected to.

## See Also

**[getpeername](https://linux.die.net/man/3/getpeername)** (3).

## Bugs

Only works on IP sockets.