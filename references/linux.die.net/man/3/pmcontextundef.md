---
title: "pmcontextundef(3): change current PMAPI context - Linux man page"
source: "https://linux.die.net/man/3/pmcontextundef"
---

# pmcontextundef(3) - Linux man page

## Name

**pmContextUndef** - change current PMAPI context

## C Synopsis

**#include <pcp/pmapi.h>**

**void pmContextUndef(void)**

**cc ... -lpcp**

## Description

An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. **[pmcd](https://linux.die.net/man/1/pmcd)** (1) on some host, or an archive log of performance metrics as created by **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1).

Calling **pmContextUndef** causes the current PMAPI context to be reset to undefined state which could be use to prevent unintentional communication with PMCD.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmdestroycontext](https://linux.die.net/man/3/pmdestroycontext)** (3), **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3) and **[pmwhichcontext](https://linux.die.net/man/3/pmwhichcontext)** (3).