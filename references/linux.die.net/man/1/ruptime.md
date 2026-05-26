---
title: "ruptime(1): host status of local machines - Linux man page"
source: "https://linux.die.net/man/1/ruptime"
---

# ruptime(1) - Linux man page

## Name

**ruptime** - show host status of local machines

## Synopsis

**ruptime** [ **-alrtu** ]

: 
  ## Description

**Ruptime** gives a status line like *uptime* for each machine on the local network; these are formed from packets broadcast by each host on the network once a minute.

Machines for which no status report has been received for 11 minutes are shown as being down.

Options:

```
-a '        Users idle an hour or more are not counted unless the  -a  flagis given.
```

: 
  **-l** ' Sort by load average.
  
  **-r** ' Reverses the sort order.
  
  **-t** ' Sort by uptime.
  
  **-u** ' Sort by number of users.
  
  The default listing is sorted by host name.
  
  ## Files

```
/var/spool/rwho/whod.*
```

data files

## See Also

**[rup](https://linux.die.net/man/1/rup)** (1), **[rwho](https://linux.die.net/man/1/rwho)** (1), **[uptime](https://linux.die.net/man/1/uptime)** (1), **[rwhod](https://linux.die.net/man/8/rwhod)** (8)

## History

**Ruptime** appeared in 4.2BSD.

Linux NetKit (0.17) August 15, 1999 Linux NetKit (0.17)