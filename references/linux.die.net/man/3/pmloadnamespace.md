---
title: pmloadnamespace(3) - Linux man page
source: "https://linux.die.net/man/3/pmloadnamespace"
---

# pmloadnamespace(3) - Linux man page

## Name

**pmLoadNameSpace** - load a local PMNS for an application

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmLoadNameSpace(const char *** *filename* **);**

**cc ... -lpcp**

## Description

If the application wants to force using a local Performance Metrics Name Space (PMNS) instead of a distributed PMNS then it must load the PMNS using **pmLoadNameSpace** or **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3). If the application is to use a distributed PMNS, then it should NOT make a call to load the PMNS explicitly.

The *filename* argument designates the PMNS of interest. For applications not requiring a tailored PMNS, the special value **PM_NS_DEFAULT** may be used for *filename* , to force the default local PMNS to be loaded.

The default local PMNS is found in the file *$PCP_VAR_DIR/pmns/root* unless the environment variable **PMNS_DEFAULT** is set, in which case the value is assumed to be the pathname to the file containing the default local PMNS.

Externally a PMNS is stored in an ASCII format as described in **[pmns](https://linux.die.net/man/4/pmns)** (4).

By default, multiple names in the PMNS are not allowed to be associated with a single Performance Metrics Identifier (PMID). **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3) provides an alternative interface with user-defined control over the processing of duplicate PMIDs in the PMNS.

**pmLoadNameSpace** returns zero on success.

## Files

*$PCP_VAR_DIR/pmns/root*

the default local PMNS, when the environment variable **PMNS_DEFAULT** is unset

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4). Values for these variables may be obtained programatically using the **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3) function.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmtrimnamespace](https://linux.die.net/man/3/pmtrimnamespace)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4), **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4) and **[pmns](https://linux.die.net/man/4/pmns)** (4).

## Diagnostics

Syntax and other errors in the parsing of the PMNS are reported on *stderr* with a message of the form ''Error Parsing ASCII PMNS: ...''.

**PM_ERR_DUPPMNS**

: It is an error to try and load more than one PMNS, or to call either **pmLoadNameSpace** and/or **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3) more than once.

**PM_ERR_PMNS**
: Syntax error in the PMNS file.

## Referenced By

**[pcpintro](https://linux.die.net/man/1/pcpintro)** (1), **[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmcpp](https://linux.die.net/man/1/pmcpp)** (1), **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3), **[pmgetchildrenstatus](https://linux.die.net/man/3/pmgetchildrenstatus)** (3), **[pmgetpmnslocation](https://linux.die.net/man/3/pmgetpmnslocation)** (3), **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3), **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3), **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3), **[pmnscomp](https://linux.die.net/man/1/pmnscomp)** (1), **[pmtraversepmns](https://linux.die.net/man/3/pmtraversepmns)** (3), **[pmunloadnamespace](https://linux.die.net/man/3/pmunloadnamespace)** (3)