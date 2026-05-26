---
title: pmgetconfig(3) - Linux man page
source: "https://linux.die.net/man/3/pmgetconfig"
---

# pmgetconfig(3) - Linux man page

## Name

**pmGetConfig** - return Performance Co-Pilot configuration variable

## C Synopsis

**#include <pcp/pmapi.h>**

**char *pmGetConfig(const char *** *variable* **);**

**cc ... -lpcp**

## Description

The **pmGetConfig** function searches for *variable* first in the environment and then, if not found, in the Performance Co-Pilot (PCP) configuration file and returns the string result. If *variable* is not already in the environment, it is added with a call to **[putenv](https://linux.die.net/man/3/putenv)** (3) before returning.

The default location of the PCP configuration file is **/etc/pcp.conf** but this may be changed by setting **PCP_CONF** in the environment to a new location, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## Return Value

If *variable* is not found in either the environment nor the PCP configuration file (or the PCP configuration file is not found and **PCP_CONF** is not set in the environment), then a fatal error message is printed and the process will **[exit](https://linux.die.net/man/2/exit)** (2). Although this sounds drastic, it is the only course of action available because the PCP configuration/installation is fatally flawed.

If this function returns, the returned value points to a string in the environment and so changing it is a bad idea. This function returns the same type as the **[getenv](https://linux.die.net/man/3/getenv)** (3) function (which should probably be a *const char ** ).

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4). Values for these variables may be obtained programatically using the **pmGetConfig** (3) function.

## See Also

**[pcpintro](https://linux.die.net/man/1/pcpintro)** (1), **[exit](https://linux.die.net/man/2/exit)** (2), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **getenv** (3C), **putenv** (3C), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4) and **[environ](https://linux.die.net/man/5/environ)** (5).

## Documentation Caveat

This manual page originated from an earlier release of PCP for **IRIX** . Although some porting effort has been made, there may be some remaining inconsistencies with PCP for **Linux** (and for other operating systems). When this documentation is updated, this caveat will be removed.

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmconfig](https://linux.die.net/man/1/pmconfig)** (1), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdaopenlog](https://linux.die.net/man/3/pmdaopenlog)** (3), **[pmdatrace](https://linux.die.net/man/3/pmdatrace)** (3), **[pmgetarchiveend](https://linux.die.net/man/3/pmgetarchiveend)** (3), **[pmgetarchivelabel](https://linux.die.net/man/3/pmgetarchivelabel)** (3), **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3), **[pmgetchildrenstatus](https://linux.die.net/man/3/pmgetchildrenstatus)** (3), **[pmgetcontexthostname](https://linux.die.net/man/3/pmgetcontexthostname)** (3), **[pmgetindom](https://linux.die.net/man/3/pmgetindom)** (3), **[pmgetindomarchive](https://linux.die.net/man/3/pmgetindomarchive)** (3), **[pmgetpmnslocation](https://linux.die.net/man/3/pmgetpmnslocation)** (3), **[pmidstr](https://linux.die.net/man/3/pmidstr)** (3), **[pmindomstr](https://linux.die.net/man/3/pmindomstr)** (3), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmlocaltime](https://linux.die.net/man/3/pmlocaltime)** (3), **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3), **[pmlookupindom](https://linux.die.net/man/3/pmlookupindom)** (3), **[pmlookupindomarchive](https://linux.die.net/man/3/pmlookupindomarchive)** (3), **[pmlookupindomtext](https://linux.die.net/man/3/pmlookupindomtext)** (3), **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3), **[pmlookuptext](https://linux.die.net/man/3/pmlookuptext)** (3), **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3), **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3), **[pmnameindom](https://linux.die.net/man/3/pmnameindom)** (3), **[pmnameindomarchive](https://linux.die.net/man/3/pmnameindomarchive)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pmnewcontextzone](https://linux.die.net/man/3/pmnewcontextzone)** (3), **[pmnewzone](https://linux.die.net/man/3/pmnewzone)** (3), **[pmns](https://linux.die.net/man/4/pmns)** (4)