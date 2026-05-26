---
title: if_nametoindex(3) - Linux man page
source: "https://linux.die.net/man/3/if_nametoindex"
---

# if_nametoindex(3) - Linux man page

## Name

if_nametoindex, if_indextoname - mappings between network interface names and indexes

## Synopsis

```
#include <net/if.h>
unsigned int if_nametoindex(const char *ifname);
char *if_indextoname(unsigned int ifindex, char *ifname);
```

## Description

The **if_nametoindex** () function returns the index of the network interface corresponding to the name *ifname* .

The **if_indextoname** () function returns the name of the network interface corresponding to the interface index *ifindex* . The name is placed in the buffer pointed to by *ifname* . The buffer must allow for the storage of at least **IF_NAMESIZE** bytes.

## Return Value

On success, **if_nametoindex** () returns the index number of the network interface; on error, 0 is returned and *errno* is set appropriately.

On success, **if_indextoname** () returns *ifname* ; on error, NULL is returned and *errno* is set appropriately.

## Errors

**if_indextoname** () may fail and set *errno* if:

**ENXIO**
: No interface found for the index.

**if_nametoindex** () and **if_indextoname** () may also fail for any of the errors specified for ***[socket](https://linux.die.net/man/2/socket)** (2)* or ***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* .

## Conforming to

RFC 3493, POSIX.1-2001.

This function first appeared in BSDi.

## See Also

***[getifaddrs](https://linux.die.net/man/3/getifaddrs)** (3)* , ***[if_nameindex](https://linux.die.net/man/3/if_nameindex)** (3)* , ***[ifconfig](https://linux.die.net/man/8/ifconfig)** (8)*