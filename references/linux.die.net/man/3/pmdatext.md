---
title: "pmdatext(3): extract metric help text for PMDA - Linux man page"
source: "https://linux.die.net/man/3/pmdatext"
---

# pmdatext(3) - Linux man page

## Name

**pmdaText** - extract metric help text for a PMDA

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/pmda.h>**

**int pmdaText(int** *ident* **, int** *type* **, char **** *buffer* **, pmdaExt *** *pmda* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

As part of the Performance Metrics Domain Agent (PMDA) API (see **[pmda](https://linux.die.net/man/3/pmda)** (3)), **pmdaText** uses the standard **[pmda](https://linux.die.net/man/3/pmda)** (3) data structures to return the help text for metric *ident* in *buffer* . The help text must be located in help text files created with **[newhelp](https://linux.die.net/man/1/newhelp)** (1), and the associated files are automatically opened by **[pmdainit](https://linux.die.net/man/3/pmdainit)** (3).

The path to the (basename of the) help text files can be set in the calls to **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3) or **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3) and overridden by the **-h** command line option in **[pmdagetopt](https://linux.die.net/man/3/pmdagetopt)** (3).

The encoding of *ident* follows the internal scheme used below the routines **[pmlookuptext](https://linux.die.net/man/3/pmlookuptext)** (3) and **[pmlookupindomtext](https://linux.die.net/man/3/pmlookupindomtext)** (3), namely *ident* encodes either a metric identifier or an instance domain identifier, according to the value of *type* .

The *type* argument is a bit mask that encodes the interpretation of *ident* and the requested form of help text, as follows: either **PM_TEXT_PMID** if *ident* is a metric identifier, or **PM_TEXT_INDOM** if *ident* is an instance domain identifier, plus either **PM_TEXT_ONELINE** for the one line help text or **PM_TEXT_HELP** for the full help text.

The *buffer* is managed internally (usually it is cached), and it should **not** be released or freed by the caller of **pmdaText** .

## Diagnostics

If the requested help text could not be obtained, **pmdaText** will return **PM_ERR_TEXT** .

## Caveat

The PMDA must be using **PMDA_PROTOCOL_2** or later, as specified in the call to **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3) or **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3).

## See Also

**[newhelp](https://linux.die.net/man/1/newhelp)** (1), **[malloc](https://linux.die.net/man/3/malloc)** (3), **[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3), **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3), **[pmdainit](https://linux.die.net/man/3/pmdainit)** (3), **[pmlookupindomtext](https://linux.die.net/man/3/pmlookupindomtext)** (3) and **[pmlookuptext](https://linux.die.net/man/3/pmlookuptext)** (3).

## Referenced By

**[pmdaopenhelp](https://linux.die.net/man/3/pmdaopenhelp)** (3)