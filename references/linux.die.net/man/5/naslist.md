---
title: "naslist(5): RADIUS naslist file - Linux man page"
source: "https://linux.die.net/man/5/naslist"
---

# naslist(5) - Linux man page

## Name

naslist - RADIUS naslist file

## Description

The *naslist* file resides in the radius database directory, by default */etc/raddb* . It contains a list of RADIUS network access servers (NASes). Every line starting with a hash sign (' **#** ') is treated as comment and ignored.

Each line of the file contains three white-space delimited fields.

client hostname
: The NAS hostname. This may be a plain hostname, or a dotted-quad IP address.

shortname
: This field is optional, and declares a short alias for the NAS.

NAStype
: Type of NAS (terminalserver). This can be *livingston* , *cisco* , *portslave* or *other* . This is passed to the external **checklogin** program when it is called to detect double logins.

The *naslist* file is read by **radiusd** on startup only.

## Files

*/etc/raddb/naslist*

## See Also

***[radiusd](https://linux.die.net/man/8/radiusd)** (8)* , ***[clients](https://linux.die.net/man/5/clients)** (5)*

## Referenced By

**[clients.conf](https://linux.die.net/man/5/clients.conf)** (5), **[dictionary](https://linux.die.net/man/5/dictionary)** (5), **[users](https://linux.die.net/man/5/users)** (5)