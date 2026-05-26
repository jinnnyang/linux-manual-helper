---
title: portmap(8) - Linux man page
source: "https://linux.die.net/man/8/portmap"
---

# portmap(8) - Linux man page

## Name

**portmap** - DARPA port to RPC program number mapper

## Synopsis

**portmap** [ **-d** ] [ **-l** ] [ **-v** ]

: 
  ## Description

**Portmap** is a server that converts RPC program numbers into DARPA protocol port numbers. It must be running in order to make RPC calls.

When an RPC server is started, it will tell **portmap** what port number it is listening to, and what RPC program numbers it is prepared to serve. When a client wishes to make an RPC call to a given program number, it will first contact **portmap** on the server machine to determine the port number where RPC packets should be sent.

**Portmap** must be started before any RPC servers are invoked.

Normally **portmap** forks and dissociates itself from the terminal like any other daemon. **Portmap** then logs errors using **[syslog](https://linux.die.net/man/3/syslog)** (3).

Option available:

```
-d '        (debug) prevents  portmap  from running as a daemon, and causeserrors and debugging information to be printed to the standarderror output.
```

: 
  **-l** ' (localhost only) causes **portmap** to only bind to the loopback interface (i.e. INADDR_LOOPBACK).
  
  **-v** ' (verbose) run **portmap** in verbose mode.
  
  This **portmap** version is protected by the **tcp_wrapper** library. You have to give the clients access to **portmap** if they should be allowed to use it. To allow connects from clients of the .bar.com domain you could use the following line in /etc/hosts.allow:
  
  portmap: .bar.com
  
  You have to use the daemon name **portmap** for the daemon name (even if the binary has a different name). For the client names you can use the keyword ALL, IP addresses, hostnames or domain names.
  
  For further information please have a look at the tcpd((8)), hosts_allow((5)) and hosts_access((5)) manual pages.
  
  ## See Also

xinetd.conf((5)), rpcinfo((8)), pmap_set((8)), pmap_dump((8)), xinetd((8)) tcpd((8)) hosts_access((5)) hosts_options((5))

## Bugs

If **portmap** crashes, all rpc servers must be restarted.

## History

The **portmap** command appeared in BSDBSD 4.3.

4.3 Berkeley Distribution March 16, 1991 4.3 Berkeley Distribution

## Referenced By

**[pmap_dump](https://linux.die.net/man/8/pmap_dump)** (8), **[pmap_set](https://linux.die.net/man/8/pmap_set)** (8), **[portmap_selinux](https://linux.die.net/man/8/portmap_selinux)** (8), **[rup](https://linux.die.net/man/1/rup)** (1), **[rusers](https://linux.die.net/man/1/rusers)** (1), **[yppasswdd](https://linux.die.net/man/8/yppasswdd)** (8), **[yppush](https://linux.die.net/man/8/yppush)** (8)