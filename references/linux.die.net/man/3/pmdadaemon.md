---
title: "pmdadaemon(3): initialize PMDA to run as daemon - Linux man page"
source: "https://linux.die.net/man/3/pmdadaemon"
---

# pmdadaemon(3) - Linux man page

## Name

**pmdaDaemon** - initialize the PMDA to run as a daemon

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/pmda.h>**

**void pmdaDaemon(pmdaInterface *** *dispatch* **, int** *interface* **, char *** *name* **, int** *domain* **, char *** *logfile* **, char *** *helptext* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

**pmdaDaemon** initializes the **pmdaInterface** structure to use the *interface* extensions assuming the **[pmda](https://linux.die.net/man/3/pmda)** (3) is to be run as a daemon. The **pmdaInterface** structure is initialized with:

*name*

The name of the agent.

*domain*

The default domain number of the agent which uniquely identifies this PMDA from other running PMDAs. This may be subsequently changed by a command line option **-d** (see **[pmdagetopt](https://linux.die.net/man/3/pmdagetopt)** (3)).

*logfile*

The default path to the log file. This may be replaced by the **-l** command line option if using **pmdaGetOpt** .

*helptext*

The default path to the help text (see **[pmdatext](https://linux.die.net/man/3/pmdatext)** (3). This may be replaced by the **-h** command line option if using **[pmdagetopt](https://linux.die.net/man/3/pmdagetopt)** (3). If no help text is installed, or you are not using **[pmdatext](https://linux.die.net/man/3/pmdatext)** (3), then this should be set to NULL.
The callbacks are initialized to **[pmdaprofile](https://linux.die.net/man/3/pmdaprofile)** (3), **[pmdafetch](https://linux.die.net/man/3/pmdafetch)** (3), **[pmdadesc](https://linux.die.net/man/3/pmdadesc)** (3), **[pmdatext](https://linux.die.net/man/3/pmdatext)** (3), **[pmdainstance](https://linux.die.net/man/3/pmdainstance)** (3) and **[pmdastore](https://linux.die.net/man/3/pmdastore)** (3).

## Diagnostics

**Unable to allocate memory for pmdaExt structure**

In addition, the *dispatch->status* field is set to a value less than zero.

**PMDA interface version** *interface* **not supported**

The *interface* version is not supported by **pmdaDaemon** .

## Caveat

The PMDA must be using **PMDA_INTERFACE_2** or later.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3), **[pmdagetopt](https://linux.die.net/man/3/pmdagetopt)** (3) and **[pmdatext](https://linux.die.net/man/3/pmdatext)** (3).

## Referenced By

**[pmdachildren](https://linux.die.net/man/3/pmdachildren)** (3), **[pmdaconnect](https://linux.die.net/man/3/pmdaconnect)** (3), **[pmdainit](https://linux.die.net/man/3/pmdainit)** (3), **[pmdaname](https://linux.die.net/man/3/pmdaname)** (3), **[pmdaopenhelp](https://linux.die.net/man/3/pmdaopenhelp)** (3), **[pmdaopenlog](https://linux.die.net/man/3/pmdaopenlog)** (3), **[pmdapmid](https://linux.die.net/man/3/pmdapmid)** (3)