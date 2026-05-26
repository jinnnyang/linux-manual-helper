---
title: pmgetcontexttimeout(3) - Linux man page
source: "https://linux.die.net/man/3/pmgetcontexttimeout"
---

# pmgetcontexttimeout(3) - Linux man page

## Name

**pmGetContextFD** , **pmGetContextTimeout** - get file descriptor associated with a PMAPI context

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmGetContextFD(int handle)
int pmGetContextTimeout(int handle)
```

**cc ... -lpcp**

## Description

An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts to connect to **[pmcd](https://linux.die.net/man/1/pmcd)** (1).

**pmGetContextFD** allows application to retrieve file descriptor used to communicate to **[pmcd](https://linux.die.net/man/1/pmcd)** (1) and use it to implement some sort of input/output multiplexing scheme.

**pmGetContextTimeout** allows application to retrive a time in milliseconds which an application must wait for the reply from **[pmcd](https://linux.die.net/man/1/pmcd)** (1). Value -1 means that there is no timeout and application must be prepared to wait as long as it takes to receive a reply.

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmloop](https://linux.die.net/man/3/pmloop)** (3), **[pmdestroycontext](https://linux.die.net/man/3/pmdestroycontext)** (3), **[pmdupcontext](https://linux.die.net/man/3/pmdupcontext)** (3), **[pmnewcontext](https://linux.die.net/man/3/pmnewcontext)** (3), **[pmcontextconnectto](https://linux.die.net/man/3/pmcontextconnectto)** (3) and **[pmwhichcontext](https://linux.die.net/man/3/pmwhichcontext)** (3).

## Diagnostics

**PM_ERR_NOCONTEXT**

: *handle* does not identify a valid PMAPI context.

**PM_ERR_NOTHOST**
: The context is not associated with PMCD.

**PM_ERR_NOTCONN**
: The connection to PMCD is not yet established.