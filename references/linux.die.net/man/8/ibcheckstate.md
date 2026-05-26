---
title: ibcheckstate(8) - Linux man page
source: "https://linux.die.net/man/8/ibcheckstate"
---

# ibcheckstate(8) - Linux man page

## Name

ibcheckstate - find ports in IB subnet which are link up but not active

## Synopsis

**ibcheckstate** [-h] [-v] [-N | -nocolor] [<topology-file> | -C ca_name -P ca_port -t(imeout) timeout_ms]

## Description

ibcheckstat is a script which uses a full topology file that was created by ibnetdiscover, scans the network to validate the port state and port physical state, and reports any ports which have a port state other than Active or a port physical state other than LinkUp.

## Options

-N | -nocolor use mono rather than color mode

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

## See Also

*****[ibnetdiscover](https://linux.die.net/man/8/ibnetdiscover)** (8)*** **,** *****[ibchecknode](https://linux.die.net/man/8/ibchecknode)** (8)*** **,** *****[ibcheckportstate](https://linux.die.net/man/8/ibcheckportstate)** (8)***

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >