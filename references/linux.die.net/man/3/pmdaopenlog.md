---
title: "pmdaopenlog(3): redirect stderr to logfile - Linux man page"
source: "https://linux.die.net/man/3/pmdaopenlog"
---

# pmdaopenlog(3) - Linux man page

## Name

**pmdaOpenLog** - redirect stderr to a logfile

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/pmda.h>**

**void pmdaOpenLog(pmdaInterface *** *dispatch* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

**pmdaOpenLog** redirects *stderr* to the logfile specified in the *dispatch* structure, set by the previous call to **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3) or **[pmdagetopt](https://linux.die.net/man/3/pmdagetopt)** (3). The first line of the log file will detail the name of the calling process, the host the process is running on, and the current time. In addition, the log is appended with the exit time of the process by a routine registered with **atexit** (3C).

## Caveat

The PMDA must be using **PMDA_PROTOCOL_2** or later, as specified in the call to **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3) or **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3).

A **[pmda](https://linux.die.net/man/3/pmda)** (3) which uses at least one **sproc** (2) may dump core on exit due to a race condition with **atexit** (2) in some versions of IRIX. There is no known solution for this problem at this time.

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4). Values for these variables may be obtained programatically using the **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3) function.

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1), **atexit** (2), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3) and **[pmdagetopt](https://linux.die.net/man/3/pmdagetopt)** (3).