---
title: pmgetpmnslocation(3) - Linux man page
source: "https://linux.die.net/man/3/pmgetpmnslocation"
---

# pmgetpmnslocation(3) - Linux man page

## Name

**pmGetPMNSLocation** - determine the location of the currently used PMNS

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmGetPMNSLocation(void);**

**cc ... -lpcp**

## Description

If an application needs to know where the Performance Metrics Name Space (PMNS) is coming from then **pmGetPMNSLocation** will return whether it is from an archive, **PMNS_ARCHIVE** , or from a local PMNS file, **PMNS_LOCAL** , or from a remote pmcd, **PMNS_REMOTE** .

This information may be useful in determining an appropriate error message depending on the PMNS' location.

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4). Values for these variables may be obtained programatically using the **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3) function.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmtrimnamespace](https://linux.die.net/man/3/pmtrimnamespace)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4) and **[pmns](https://linux.die.net/man/4/pmns)** (4).

## Diagnostics

**PM_ERR_NOPMNS**

: If is not possible to determine where the location of the PMNS is. This could be due to problems with the current context or being unable to load a local PMNS.