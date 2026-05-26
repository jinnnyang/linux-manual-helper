---
title: ibclearerrors(8) - Linux man page
source: "https://linux.die.net/man/8/ibclearerrors"
---

# ibclearerrors(8) - Linux man page

## Name

ibclearerrors - clear error counters in IB subnet

## Synopsis

**ibclearerrors** [-h] [-N | -nocolor] [<topology-file> | -C ca_name -P ca_port -t(imeout) timeout_ms]

## Description

ibclearerrors is a script which clears the PMA error counters in PortCounters by either walking the IB subnet topology or using an already saved topology file.

## Options

-N | -nocolor use mono rather than color mode

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

## See Also

*****[ibnetdiscover](https://linux.die.net/man/8/ibnetdiscover)** (8)*** **,** *****[perfquery](https://linux.die.net/man/8/perfquery)** (8)***

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >