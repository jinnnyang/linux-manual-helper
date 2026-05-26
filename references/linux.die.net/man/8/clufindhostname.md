---
title: clufindhostname(8) - Linux man page
source: "https://linux.die.net/man/8/clufindhostname"
---

# clufindhostname(8) - Linux man page

## Name

clufindhostname - Find a hostname or IP address given the other.

## Synopsis

**clufindhostname [-i <ip_address>] [-n <hostname>]**

## Description

The **clufindhostname** command is a wrapper around ***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* and ***[gethostbyaddr](https://linux.die.net/man/3/gethostbyaddr)** (3)* .

## Options

-i <ip_address>
: Call ***[gethostbyaddr](https://linux.die.net/man/3/gethostbyaddr)** (3)* on specified IP address.

-n <hostname>
: Call ***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* on specified hostname.

## See Also

***[host](https://linux.die.net/man/1/host)** (1)* , ***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* , ***[gethostbyaddr](https://linux.die.net/man/3/gethostbyaddr)** (3)*