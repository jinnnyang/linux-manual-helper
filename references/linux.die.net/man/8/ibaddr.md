---
title: "ibaddr(8): query InfiniBand address - Linux man page"
source: "https://linux.die.net/man/8/ibaddr"
---

# ibaddr(8) - Linux man page

## Name

ibaddr - query InfiniBand address(es)

## Synopsis

**ibaddr** [-d(ebug)] [-D(irect)] [-G(uid)] [-l(id_show)] [-g(id_show)] [-C ca_name] [-P ca_port] [-t(imeout) timeout_ms] [-V(ersion)] [-h(elp)] [<lid | dr_path | guid>]

## Description

Display the lid (and range) as well as the GID address of the port specified (by DR path, lid, or GUID) or the local port by default.

Note: this utility can be used as simple address resolver.

## Options

**-G** , **--Guid**
: show lid range and gid for GUID address

**-l** , **--lid_show**
: show lid range only

**-L** , **--Lid_show**
: show lid range (in decimal) only

**-g** , **--gid_show**
: show gid address only

## Common Options

Most OpenIB diagnostics take the following common flags. The exact list of supported flags per utility can be found in the usage message and can be shown using the util_name -h syntax.

# Debugging flags

-d raise the IB debugging level. May be used several times (-ddd or -d -d -d).

-e show send and receive errors (timeouts and others)

-h show the usage message

-v increase the application verbosity level. May be used several times (-vv or -v -v -v)

-V show the version info.

# Addressing flags

-D use directed path address arguments. The path is a comma separated list of out ports.  
Examples:  
"0" # self port  
"0,1,2,1,4" # out via port 1, then 2, ...

-G use GUID address argument. In most cases, it is the Port GUID. Example:  
"0x08f1040023"

-s <smlid> use 'smlid' as the target lid for SM/SA queries.

# Other common flags:

-C <ca_name> use the specified ca_name.

-P <ca_port> use the specified ca_port.

-t <timeout_ms> override the default timeout for the solicited mads.

Multiple CA/Multiple Port Support

When no IB device or port is specified, the port to use is selected by the following criteria:

1. the first port that is ACTIVE.

2. if not found, the first port that is UP (physical link up).

If a port and/or CA name is specified, the user request is attempted to be fulfilled, and will fail if it is not possible.

## Examples

ibaddr # local port's address

ibaddr 32 # show lid range and gid of lid 32

ibaddr -G 0x8f1040023 # same but using guid address

ibaddr -l 32 # show lid range only

ibaddr -L 32 # show decimal lid range only

ibaddr -g 32 # show gid address only

## See Also

***[ibroute](https://linux.die.net/man/8/ibroute)** (8)* , ***[ibtracert](https://linux.die.net/man/8/ibtracert)** (8)*

## Author

Hal Rosenstock
: < *[halr@voltaire.com](mailto:halr@voltaire.com)* >

## Referenced By

**[ibcheckerrs](https://linux.die.net/man/8/ibcheckerrs)** (8), **[ibchecknode](https://linux.die.net/man/8/ibchecknode)** (8), **[ibcheckport](https://linux.die.net/man/8/ibcheckport)** (8), **[ibcheckportstate](https://linux.die.net/man/8/ibcheckportstate)** (8), **[ibcheckportwidth](https://linux.die.net/man/8/ibcheckportwidth)** (8), **[ibdatacounts](https://linux.die.net/man/8/ibdatacounts)** (8)