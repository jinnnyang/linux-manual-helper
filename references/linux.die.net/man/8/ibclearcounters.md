---
title: ibclearcounters(8) - Linux man page
source: "https://linux.die.net/man/8/ibclearcounters"
---

# ibclearcounters(8) - Linux man page

## Name

ibclearcounters - clear port counters in IB subnet

## Synopsis

**ibclearcounters** [-h] [<topology-file> | -C ca_name -P ca_port -t(imeout) timeout_ms]

## Description

ibclearcounters is a script that clears the PMA port counters by either walking the IB subnet topology or using an already saved topology file.

## Options

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

## See Also

*****[ibnetdiscover](https://linux.die.net/man/8/ibnetdiscover)** (8)*** **,** *****[perfquery](https://linux.die.net/man/8/perfquery)** (8)***

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >