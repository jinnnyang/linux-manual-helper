---
title: "ibchecknet(8): validate IB subnet/report errors - Linux man page"
source: "https://linux.die.net/man/8/ibchecknet"
---

# ibchecknet(8) - Linux man page

## Name

ibchecknet - validate IB subnet and report errors

## Synopsis

**ibchecknet** [-h] [-N | -nocolor] [<topology-file> | -C ca_name -P ca_port -t(imeout) timeout_ms]

## Description

ibchecknet is a script which uses a full topology file that was created by ibnetdiscover, and scans the network to validate the connectivity and reports errors (from port counters).

## Options

-N | -nocolor use mono rather than color mode

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

## See Also

*****[ibnetdiscover](https://linux.die.net/man/8/ibnetdiscover)** (8)*** **,** *****[ibchecknode](https://linux.die.net/man/8/ibchecknode)** (8)*** **,** *****[ibcheckport](https://linux.die.net/man/8/ibcheckport)** (8)*** **,** *****[ibcheckerrs](https://linux.die.net/man/8/ibcheckerrs)** (8)***

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >