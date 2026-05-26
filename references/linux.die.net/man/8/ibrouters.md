---
title: ibrouters(8) - Linux man page
source: "https://linux.die.net/man/8/ibrouters"
---

# ibrouters(8) - Linux man page

## Name

ibrouters - show InfiniBand router nodes in topology

## Synopsis

**ibrouters** [-h] [<topology-file> | -C ca_name -P ca_port -t(imeout) timeout_ms]

## Description

ibrouters is a script which either walks the IB subnet topology or uses an already saved topology file and extracts the Rt nodes.

## Options

-h show the usage message

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

## See Also

*****[ibnetdiscover](https://linux.die.net/man/8/ibnetdiscover)** (8)***

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >