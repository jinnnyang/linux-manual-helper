---
title: "pmusecontext(3): change current PMAPI context - Linux man page"
source: "https://linux.die.net/man/3/pmusecontext"
---

# pmusecontext(3) - Linux man page

## Name

**pmUseContext** - change current PMAPI context

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmUseContext(int** *handle* **);**

**cc ... -lpcp**

## Description

An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. **[pmcd](https://linux.die.net/man/1/pmcd)** (1) on some host, or an archive log of performance metrics as created by **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1).

Calling **pmUseContext** causes the current PMAPI context to be set to the context identified by *handle* . The value of *handle* must be one returned from an earlier call to **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3) or **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3).

Below the PMAPI, all contexts used by an application are saved in their most recently modified state, so **pmUseContext** restores the context to the state it was in the last time the context was used, not the state of the context when it was established.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmdestroycontext](https://linux.die.net/man/3/pmdestroycontext)** (3), **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3) and **[pmwhichcontext](https://linux.die.net/man/3/pmwhichcontext)** (3).

## Diagnostics

**PM_ERR_NOCONTEXT**

: *handle* does not identify a valid PMAPI context

## Referenced By

**[pmaddprofile](https://linux.die.net/man/3/pmaddprofile)** (3), **[pmdelprofile](https://linux.die.net/man/3/pmdelprofile)** (3), **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3), **[pmistart](https://linux.die.net/man/3/pmistart)** (3), **[pmreconnectcontext](https://linux.die.net/man/3/pmreconnectcontext)** (3)