---
title: "socklist(8): list of open sockets - Linux man page"
source: "https://linux.die.net/man/8/socklist"
---

# socklist(8) - Linux man page

## Name

socklist - display list of open sockets

## Synopsis

**socklist**

## Description

**socklist** is a Perl script that gives you a list of all open sockets, enumerating types, port, inode, uid, pid, fd and the program to which it belongs.

## Options

None.

## Files

**/proc/*/fd/***
: File descriptors.

**/proc/net/tcp**
: List of TCP sockets.

**/proc/net/udp**
: List of UDP sockets.

**/proc/net/raw**
: List of raw sockets.

## Bugs

None as yet.

## See Also

***[procinfo](https://linux.die.net/man/8/procinfo)** (8)* , ***[netstat](https://linux.die.net/man/8/netstat)** (8)* .

## Author

Larry Doolittle <[ldoolitt@jlab.org](mailto:ldoolitt@jlab.org)>