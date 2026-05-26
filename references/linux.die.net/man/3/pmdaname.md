---
title: pmdaname(3) - Linux man page
source: "https://linux.die.net/man/3/pmdaname"
---

# pmdaname(3) - Linux man page

## Name

**pmdaName** - translate a PMID to a set of dynamic performance metric names

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/pmda.h>**

**int pmdaName(pmID** *pmid* **, char ***** *nameset* **, pmdaExt *** *pmda* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

As part of the Performance Metrics Domain Agent (PMDA) API (see **[pmda](https://linux.die.net/man/3/pmda)** (3)), **pmdaName** is the generic callback for translating a *pmid* into one or more dynamic metric names ( *nameset* ).

Because implementing dynamic performance metrics requires specific PMDA support, and the facility is an optional component of a PMDA (most PMDAs do **not** support dynamic performance metrics), **pmdaName** is a skeleton implementation that returns **PM_ERR_NAME** .

A PMDA that supports dynamic performance metrics will provide a private callback that replaces **pmdaName** (by assignment to *version.four.name* of the *pmdaInterface* structure) and implements the translation from a *pmid* to a set of dynamic performance metric names returned via *nameset* . The behaviour, return values and memory allocation rules for *nameset* are the same as for **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3).

## Diagnostics

**pmdaName** returns **PM_ERR_PMID** if the name is not recognized or cannot be translated. otherwise the number of metric names found (most commonly 1).

## Caveat

The PMDA must be using **PMDA_PROTOCOL_4** or later, as specified in the call to **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3) or **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3).

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3), **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3), **[pmdamain](https://linux.die.net/man/3/pmdamain)** (3), **[pmnameall](https://linux.die.net/man/3/pmnameall)** (3) and **[pmnameid](https://linux.die.net/man/3/pmnameid)** (3).