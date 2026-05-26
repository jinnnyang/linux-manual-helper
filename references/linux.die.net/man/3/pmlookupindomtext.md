---
title: pmlookupindomtext(3) - Linux man page
source: "https://linux.die.net/man/3/pmlookupindomtext"
---

# pmlookupindomtext(3) - Linux man page

## Name

**pmLookupInDomText** - return text describing a performance metrics instance domain

## C Synopsis

**#include <pcp/pmapi.h>**

```
int pmLookupInDomText(pmInDom   indom  , int   level  , char **  buffer  );
```

**cc ... -lpcp**

## Description

Provided the source of metrics from the current Performance Metrics Application Programming Interface (PMAPI) context is a host, retrieve descriptive text about the performance metrics instance domain identified by *indom* .

The value for the instance domain *indom* is typically extracted from a *pmDesc* structure, following a call to **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3) for a particular performance metric.

The argument *level* should be **PM_TEXT_ONELINE** for a one-line summary, else **PM_TEXT_HELP** for a more verbose description, suited to a help dialog.

The space pointed to by *buffer* will have been allocated in **pmLookupInDomText** with **malloc** (3C), and it is the responsibility of the caller to **free** (3C) the space when it is no longer required.

**pmLookupInDomText** returns zero on success.

## See Also

**[chkhelp](https://linux.die.net/man/1/chkhelp)** (1), **[newhelp](https://linux.die.net/man/1/newhelp)** (1), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3), **[pmlookuptext](https://linux.die.net/man/3/pmlookuptext)** (3), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

## Diagnostics

**PM_ERR_NOTHOST**

: if the current PMAPI context is an archive log (help and one-line text is not maintained in the archive logs)

## Referenced By

**[pcpintro](https://linux.die.net/man/3/pcpintro)** (3), **[pmdatext](https://linux.die.net/man/3/pmdatext)** (3)