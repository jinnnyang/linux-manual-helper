---
title: dump_mfts(8) - Linux man page
source: "https://linux.die.net/man/8/dump_mfts"
---

# dump_mfts(8) - Linux man page

## Name

dump_lfts.sh - dump InfiniBand multicast forwarding tables

## Synopsis

**dump_mfts.sh** [-h] [-D] [-C ca_name] [-P ca_port] [-t(imeout) timeout_ms] [>/path/to/file]

## Description

dump_mfts.sh is a script which dumps the InfiniBand multicast forwarding tables (MFTs) in the switch nodes in the subnet.

## Options

**-D**
: dump forwarding tables using direct routed rather than LID routed SMPs

**-h**
: show help

**-C** <ca_name>
: use the specified ca_name.

**-P** <ca_port>
: use the specified ca_port.

**-t** <timeout_ms>
: override the default timeout for the solicited mads.

## See Also

*****[dump_lfts](https://linux.die.net/man/8/dump_lfts)** (8)*** **,** *****[ibroute](https://linux.die.net/man/8/ibroute)** (8)*** **,** *****[ibswitches](https://linux.die.net/man/8/ibswitches)** (8)*** **,** *****[opensm](https://linux.die.net/man/8/opensm)** (8)***

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >