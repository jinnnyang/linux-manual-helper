---
title: "pmdestroycontext(3): destroy PMAPI context - Linux man page"
source: "https://linux.die.net/man/3/pmdestroycontext"
---

# pmdestroycontext(3) - Linux man page

## Name

**pmDestroyContext** - destroy a PMAPI context

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmDestroyContext(int** *handle* **);**

**cc ... -lpcp**

## Description

An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. **[pmcd](https://linux.die.net/man/1/pmcd)** (1) on some host, or an archive log of performance metrics as created by **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1).

**pmDestroyContext** destroys the PMAPI context identified by *handle* . Typically this would imply some termination of a connection to a PMCD or closing an archive log file, and orderly clean-up.

The context must have been previously created using **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3) or **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3).

On success, **pmDestroyContext** returns zero. If *handle* was the current PMAPI context, then the current context becomes undefined. This means the application must explicitly re-establish a valid PMAPI context with **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3), or create a new context with **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3) or **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3), before the next PMAPI operation that requires a PMAPI context.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3) and **[pmwhichcontext](https://linux.die.net/man/3/pmwhichcontext)** (3).

## Diagnostics

**PM_ERR_NOCONTEXT**

: *handle* does not identify a valid PMAPI context

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmcontextundef](https://linux.die.net/man/3/pmcontextundef)** (3), **[pmgetcontextfd](https://linux.die.net/man/3/pmgetcontextfd)** (3)