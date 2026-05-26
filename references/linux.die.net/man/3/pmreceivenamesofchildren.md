---
title: pmreceivenamesofchildren(3) - Linux man page
source: "https://linux.die.net/man/3/pmreceivenamesofchildren"
---

# pmreceivenamesofchildren(3) - Linux man page

## Name

**pmGetChildren** - return the descendent nodes of a PMNS node

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmGetChildren(const char *  name  , char ***  offspring  );
```

**cc ... -lpcp**

## Description

Given a fully qualified pathname to a node in the current Performance Metrics Name Space (PMNS), as identified by *name* , **pmGetChildren** returns via *offspring* a list of the relative names of all of the immediate descendent nodes of *name* in the current PMNS.

As a special case, if *name* is an empty string (i.e. **""** ), the immediate descendents of the root node in the PMNS will be returned.

Normally, **pmGetChildren** will return the number of descendent names discovered, else a value less than zero for an error. The value zero indicates that *name* is a valid metric name, i.e. is associated with a leaf node in the PMNS.

The resulting list of pointers *offspring* **and** the values (the relative names) that the pointers reference will have been allocated by **pmGetChildren** with a single call to **malloc** (3C), and it is the responsibility of the **pmGetChildren** caller to **free** ( *offspring* ) to release the space when it is no longer required.

When an error occurs, or *name* is a leaf node (i.e. the result of **pmGetChildren** is less than one), *offspring* is undefined (no space will have been allocated, and so calling **free** (3C) is a singularly bad idea).

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4). Values for these variables may be obtained programatically using the **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3) function.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetchildrenstatus](https://linux.die.net/man/3/pmgetchildrenstatus)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3), **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4) and **[pmns](https://linux.die.net/man/4/pmns)** (4).

## Diagnostics

**PM_ERR_NOPMNS**

: Failed to access a PMNS for operation. Note that if the application hasn't a priori called **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3) and wants to use the distributed PMNS, then a call to **pmGetChildren** must be made inside a current context.

**PM_ERR_NAME**
: The pathname *name* is not valid in the current PMNS

**PM_ERR_***
: Other diagnostics are for protocol failures when accessing the distributed PMNS.