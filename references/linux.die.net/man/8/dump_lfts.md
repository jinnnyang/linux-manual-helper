---
title: dump_lfts(8) - Linux man page
source: "https://linux.die.net/man/8/dump_lfts"
---

# dump_lfts(8) - Linux man page

## Name

dump_lfts.sh - dump InfiniBand unicast forwarding tables

## Synopsis

**dump_lfts.sh** [-h] [-D] [-C ca_name] [-P ca_port] [-t(imeout) timeout_ms] [>/path/to/dump-file]

## Description

dump_lfts.sh is a script which dumps the InfiniBand unciast forwarding tables (MFTs) in the switch nodes in the subnet.

The dump file format is compatible with loading into OpenSM using the -R file -U /path/to/dump-file syntax.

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

*****[dump_mfts](https://linux.die.net/man/8/dump_mfts)** (8)*** **,** *****[ibroute](https://linux.die.net/man/8/ibroute)** (8)*** **,** *****[ibswitches](https://linux.die.net/man/8/ibswitches)** (8)*** **,** *****[opensm](https://linux.die.net/man/8/opensm)** (8)***

## Authors

Sasha Khapyorsky
: < *[sashak@voltaire.com](mailto:sashak@voltaire.com)* >

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >

## Referenced By

**[check_lft_balance](https://linux.die.net/man/8/check_lft_balance)** (8)