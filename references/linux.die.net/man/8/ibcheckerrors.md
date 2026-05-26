---
title: ibcheckerrors(8) - Linux man page
source: "https://linux.die.net/man/8/ibcheckerrors"
---

# ibcheckerrors(8) - Linux man page

## Name

ibcheckerrors - validate IB subnet and report errors

## Synopsis

**ibcheckerrors** [-h] [-b] [-v] [-N | -nocolor] [<topology-file> | -C ca_name -P ca_port -t(imeout) timeout_ms]

## Description

ibcheckerrors is a script which uses a full topology file that was created by ibnetdiscover, scans the network to validate the connectivity and reports errors (from port counters).

## Options

-v increase the verbosity level

-b brief mode. Reduce the output to show only if errors are present, not what they are.

-N | -nocolor use mono rather than color mode

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

## See Also

*****[ibnetdiscover](https://linux.die.net/man/8/ibnetdiscover)** (8)*** **,** *****[ibchecknode](https://linux.die.net/man/8/ibchecknode)** (8)*** **,** *****[ibcheckport](https://linux.die.net/man/8/ibcheckport)** (8)*** **,** *****[ibcheckerrs](https://linux.die.net/man/8/ibcheckerrs)** (8)***

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >