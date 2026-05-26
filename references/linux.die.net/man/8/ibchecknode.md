---
title: "ibchecknode(8): validate IB node/report errors - Linux man page"
source: "https://linux.die.net/man/8/ibchecknode"
---

# ibchecknode(8) - Linux man page

## Name

ibchecknode - validate IB node and report errors

## Synopsis

**ibchecknode** [-h] [-v] [-N | -nocolor] [-G] [-C ca_name] [-P ca_port] [-t(imeout) timeout_ms] <lid|guid>

## Description

Check connectivity and do some simple sanity checks for the specified node. Port address is a lid unless -G option is used to specify a GUID address.

## Options

-G use GUID address argument. In most cases, it is the Port GUID. Example:  
"0x08f1040023"

-v increase the verbosity level

-N | -nocolor use mono rather than color mode

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

## Example

ibchecknode 2 # check node via lid 2

## See Also

*****[smpquery](https://linux.die.net/man/8/smpquery)** (8)*** **,** *****[ibaddr](https://linux.die.net/man/8/ibaddr)** (8)***

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >

## Referenced By

**[ibcheckerrors](https://linux.die.net/man/8/ibcheckerrors)** (8), **[ibchecknet](https://linux.die.net/man/8/ibchecknet)** (8), **[ibcheckstate](https://linux.die.net/man/8/ibcheckstate)** (8), **[ibcheckwidth](https://linux.die.net/man/8/ibcheckwidth)** (8)