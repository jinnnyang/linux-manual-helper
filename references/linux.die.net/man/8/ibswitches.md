---
title: ibswitches(8) - Linux man page
source: "https://linux.die.net/man/8/ibswitches"
---

# ibswitches(8) - Linux man page

## Name

ibswitches- show InfiniBand switch nodes in topology

## Synopsis

**ibswitches** [-h] [<topology-file> | -C ca_name -P ca_port -t(imeout) timeout_ms]

## Description

ibswitches is a script which either walks the IB subnet topology or uses an already saved topology file and extracts the switch nodes.

## Options

-h show the usage message

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

## See Also

*****[ibnetdiscover](https://linux.die.net/man/8/ibnetdiscover)** (8)***

## Dependencies

ibnetdiscover, ibnetdiscover

format

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >

## Referenced By

**[dump_lfts](https://linux.die.net/man/8/dump_lfts)** (8), **[dump_mfts](https://linux.die.net/man/8/dump_mfts)** (8)