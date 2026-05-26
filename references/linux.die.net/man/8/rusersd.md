---
title: "rusersd(8): logged in users server - Linux man page"
source: "https://linux.die.net/man/8/rusersd"
---

# rusersd(8) - Linux man page

## Name

**rpc.rusersd** - logged in users server

## Synopsis

**/usr/sbin/rpc.rusersd**

## Description

**rpc.rusersd** is a server which returns information about users currently logged in to the system.

The currently logged in users are queried using the **[rusers](https://linux.die.net/man/1/rusers)** (1) command. The **rpc.rusersd** daemon is normally invoked by **inetd** (8).

**rpc.rusersd** uses an RPC protocol defined in */usr/include/rpcsvc/rusers.x* .

## See Also

**[rusers](https://linux.die.net/man/1/rusers)** (1), **[who](https://linux.die.net/man/1/who)** (1), **[w](https://linux.die.net/man/1/w)** (1), **inetd** (8)

Linux NetKit (0.17) June 7, 1993 Linux NetKit (0.17)