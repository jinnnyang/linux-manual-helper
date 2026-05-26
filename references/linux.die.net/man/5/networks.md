---
title: "networks(5): network name info - Linux man page"
source: "https://linux.die.net/man/5/networks"
---

# networks(5) - Linux man page

## Name

networks - network name information

## Description

The file */etc/networks* is a plain ASCII file that describes known DARPA networks and symbolic names for these networks. Each line represents a network and has the following structure:

> *name* number aliases ...

where the fields are delimited by spaces or tabs. Empty lines are ignored. The hash character ( **#** ) indicates the start of a comment: this character, and the remaining characters up to the end of the current line, are ignored by library functions that process the file.

The field descriptions are:

*name*
: The symbolic name for the network. Network names can contain any printable characters execept white-space characters or the comment character.

*number*
: The official number for this network in numbers-and-dots notation (see ***[inet](https://linux.die.net/man/3/inet)** (3)* ). The trailing ".0" (for the host component of the network address) may be omitted.

*aliases*
: Optional aliases for the network.

This file is read by the ***[route](https://linux.die.net/man/8/route)** (8)* and ***[netstat](https://linux.die.net/man/8/netstat)** (8)* utilities. Only Class A, B or C networks are supported, partitioned networks (i.e., network/26 or network/28) are not supported by this facility.

## Files

*/etc/networks*
: The networks definition file.

## See Also

***[getnetbyaddr](https://linux.die.net/man/3/getnetbyaddr)** (3)* , ***[getnetbyname](https://linux.die.net/man/3/getnetbyname)** (3)* , ***[getnetent](https://linux.die.net/man/3/getnetent)** (3)* , ***[netstat](https://linux.die.net/man/8/netstat)** (8)* , ***[route](https://linux.die.net/man/8/route)** (8)*

## Referenced By

**[getnetent_r](https://linux.die.net/man/3/getnetent_r)** (3), **[inet_addr](https://linux.die.net/man/3/inet_addr)** (3), **[libbind-getnetent](https://linux.die.net/man/3/libbind-getnetent)** (3), **[libbind-irs.conf](https://linux.die.net/man/5/libbind-irs.conf)** (5), **[snmpnetstat](https://linux.die.net/man/1/snmpnetstat)** (1), **[tcpflow](https://linux.die.net/man/1/tcpflow)** (1)