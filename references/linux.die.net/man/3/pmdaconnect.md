---
title: pmdaconnect(3) - Linux man page
source: "https://linux.die.net/man/3/pmdaconnect"
---

# pmdaconnect(3) - Linux man page

## Name

**pmdaConnect** - establish a connection between a daemon PMDA and PMCD

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/pmda.h>**

**void pmdaConnect(pmdaInterface *** *dispatch* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

**pmdaConnect** initializes an IPC channel between a **[pmda](https://linux.die.net/man/3/pmda)** (3) and the **[pmcd](https://linux.die.net/man/1/pmcd)** (1) process on the local host. The type of the connection is dependent on the *e_io* field of the **pmdaExt** structure:

**pmdaPipe**

Use **stdin** / **stdout** to communicate; assumes this is a pipe created by **pmcd** before the **[pmda](https://linux.die.net/man/3/pmda)** (3) was launched.

**pmdaInet**

Assume **[pmcd](https://linux.die.net/man/1/pmcd)** (1) will establish a connection to an internet domain socket set up by the **[pmda](https://linux.die.net/man/3/pmda)** (3). The name or number of the port must be specified in the *e_sockname* or *e_port* fields of the **pmdaExt** structure, respectively.

**pmdaUnix**

Assume **[pmcd](https://linux.die.net/man/1/pmcd)** (1) will establish a connection to a unix domain socket set up by the **[pmda](https://linux.die.net/man/3/pmda)** (3). The port number must be specified in the *e_port* field of the **pmdaExt structure.**

**pmdaUnknown**

The initial value of *e_io* which defaults to using **stdin** / **stdout** .
The relevant **pmdaExt** fields are initialized by **[pmdainit](https://linux.die.net/man/3/pmdainit)** (3) and set by **[pmdagetopt](https://linux.die.net/man/3/pmdagetopt)** (3), so most PMDAs should not need to access or modify them.

## Diagnostics

**pmdaConnect** will log the type of connection made to **[pmcd](https://linux.die.net/man/1/pmcd)** (1) if the **[pmapi](https://linux.die.net/man/3/pmapi)** (3) debug control variable ( **pmDebug** ) has the **DBG_TRACE_LIBPMDA** flag set.

If an error occurs that is unrecoverable, *dispatch->status* is set to a value less than 0, otherwise it is zero or positive.

## Caveat

The PMDA must be using **PMDA_INTERFACE_2** or later, as specified in the call to **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3).

## See Also

**[pmcd](https://linux.die.net/man/1/pmcd)** (1), **[pipe](https://linux.die.net/man/2/pipe)** (2), **[socket](https://linux.die.net/man/2/socket)** (2), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3), **[pmdagetopt](https://linux.die.net/man/3/pmdagetopt)** (3) and **[pmdainit](https://linux.die.net/man/3/pmdainit)** (3).