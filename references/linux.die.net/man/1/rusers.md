---
title: rusers(1) - Linux man page
source: "https://linux.die.net/man/1/rusers"
---

# rusers(1) - Linux man page

## Name

**rusers** - who is logged in to machines on local network

## Synopsis

**rusers** [ **-al** ] [ *host ...* ]

: 
  ## Description

The **rusers** command produces output similar to who, but for the list of hosts or all machines on the local network. For each host responding to the rusers query, the hostname with the names of the users currently logged on is printed on each line. The rusers command will wait for one minute to catch late responders.

The following options are available:

```
-a '        Print all machines responding even if no one is currentlylogged in.
```

: 
  **-l** ' Print a long format listing. This includes the user name, host name, tty that the user is logged in to, the date and time the user logged in, the amount of time since the user typed on the keyboard, and the remote host they logged in from (if applicable).
  
  ## Diagnostics

```
rusers: RPC: Program not registered
```

: 
  The **[rpc.rusersd](https://linux.die.net/man/8/rpc.rusersd)** (8) daemon has not been started on the remote host.
  
  rusers: RPC: Timed out  
  A communication error occurred. Either the network is excessively congested, or the **[rpc.rusersd](https://linux.die.net/man/8/rpc.rusersd)** (8) daemon has terminated on the remote host.
  
  rusers: RPC: Port mapper failure - RPC: Timed out  
  The remote host is not running the portmapper (see **[portmap](https://linux.die.net/man/8/portmap)** (8) ), and cannot accomodate any RPC-based services. The host may be down.
  
  ## See Also

**[rwho](https://linux.die.net/man/1/rwho)** (1) **[users](https://linux.die.net/man/1/users)** (1), **[who](https://linux.die.net/man/1/who)** (1), **[portmap](https://linux.die.net/man/8/portmap)** (8), **[rpc.rusersd](https://linux.die.net/man/8/rpc.rusersd)** (8)

## History

The **rusers** command appeared in SunOS.

## Bugs

The sorting options are not implemented.

Linux NetKit (0.17) August 15, 1999 Linux NetKit (0.17)