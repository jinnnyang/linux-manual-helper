---
title: "ibhosts(8): InfiniBand host nodes in topology - Linux man page"
source: "https://linux.die.net/man/8/ibhosts"
---

# ibhosts(8) - Linux man page

## Name

ibhosts - show InfiniBand host nodes in topology

## Synopsis

**ibhosts** [-h] [<topology-file> | -C ca_name -P ca_port -t(imeout) timeout_ms]

## Description

ibhosts is a script which either walks the IB subnet topology or uses an already saved topology file and extracts the CA nodes.

## Options

-h show the usage message

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

## See Also

*****[ibnetdiscover](https://linux.die.net/man/8/ibnetdiscover)** (8)***

## Dependencies

ibnetdiscover, ibnetdiscover format

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >