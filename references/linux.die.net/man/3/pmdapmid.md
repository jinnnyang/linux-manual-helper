---
title: pmdapmid(3) - Linux man page
source: "https://linux.die.net/man/3/pmdapmid"
---

# pmdapmid(3) - Linux man page

## Name

**pmdaPMID** - translate a dynamic performance metric name into a PMID

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/pmda.h>**

**int pmdaPMID(char *** *name* **, pmID *** *pmid* **, pmdaExt *** *pmda* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

As part of the Performance Metrics Domain Agent (PMDA) API (see **[pmda](https://linux.die.net/man/3/pmda)** (3)), **pmdaPMID** is the generic callback for translating a dynamic metric *name* into a PMID ( *pmid* ).

Because implementing dynamic performance metrics requires specific PMDA support, and the facility is an optional component of a PMDA (most PMDAs do **not** support dynamic performance metrics), **pmdaPMID** is a skeleton implementation that returns **PM_ERR_NAME** .

A PMDA that supports dynamic performance metrics will provide a private callback that replaces **pmdaPMID** (by assignment to *version.four.pmid* of the *pmdaInterface* structure) and implements the translation from a dynamic performance metric *name* into the associated *pmid* .

## Diagnostics

**pmdaPMID** returns **PM_ERR_NAME** if the name is not recognized or cannot be translated, else returns 0.

## Caveat

The PMDA must be using **PMDA_PROTOCOL_4** or later, as specified in the call to **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3) or **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3).

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3), **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3), **[pmdamain](https://linux.die.net/man/3/pmdamain)** (3) and **[pmlookupname](https://linux.die.net/man/3/pmlookupname)** (3).