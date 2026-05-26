---
title: "pmdupcontext(3): duplicate PMAPI context - Linux man page"
source: "https://linux.die.net/man/3/pmdupcontext"
---

# pmdupcontext(3) - Linux man page

## Name

**pmDupContext** - duplicate a PMAPI context

## C Synopsis

**#include <pcp/pmapi.h>**

**int pmDupContext(void);**

**cc ... -lpcp**

## Description

An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. **[pmcd](https://linux.die.net/man/1/pmcd)** (1) on some host, or an archive log of performance metrics as created by **[pmlogger](https://linux.die.net/man/1/pmlogger)** (1).

Calling **pmDupContext** will replicate the current PMAPI context, returning a handle for the new context that may be used with subsequent calls to **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3).

Once created, the duplicated context and the original context have independent existence, and so their instance profiles and collection time (relevant only for archive contexts) may be independently varied.

The newly replicated context becomes the current context.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3) and **[pmusecontext](https://linux.die.net/man/3/pmusecontext)** (3).

## Referenced By

**[pmcontextundef](https://linux.die.net/man/3/pmcontextundef)** (3), **[pmdestroycontext](https://linux.die.net/man/3/pmdestroycontext)** (3), **[pmfetch](https://linux.die.net/man/3/pmfetch)** (3), **[pmgetarchivelabel](https://linux.die.net/man/3/pmgetarchivelabel)** (3), **[pmgetcontextfd](https://linux.die.net/man/3/pmgetcontextfd)** (3), **[pmgetcontexthostname](https://linux.die.net/man/3/pmgetcontexthostname)** (3), **[pmwhichcontext](https://linux.die.net/man/3/pmwhichcontext)** (3)