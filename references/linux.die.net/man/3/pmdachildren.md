---
title: pmdachildren(3) - Linux man page
source: "https://linux.die.net/man/3/pmdachildren"
---

# pmdachildren(3) - Linux man page

## Name

**pmdaChildren** - translate a PMID to a set of dynamic performance metric names

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/pmda.h>**

**int pmdaChildren(char *** *name* **, int** *traverse* **, char ***** *offspring* **, int **** *status* **, pmdaExt *** *pmda* **);**

**cc ... -lpcp_pmda -lpcp**

## Description

As part of the Performance Metrics Domain Agent (PMDA) API (see **[pmda](https://linux.die.net/man/3/pmda)** (3)), **pmdaChildren** is the generic callback for returning dynamic metric names (and their status) that are descendents of *name* .

Because implementing dynamic performance metrics requires specific PMDA support, and the facility is an optional component of a PMDA (most PMDAs do **not** support dynamic performance metrics), **pmdaChildren** is a skeleton implementation that returns **PM_ERR_NAME** .

A PMDA that supports dynamic performance metrics will provide a private callback that replaces **pmdaChildren** (by assignment to *version.four.children* of the *pmdaInterface* structure) and takes the initial metric *name* and returns names via *offspring* [] and the leaf or non-leaf status of each via *status* [].

If *traverse* is 0, then the behaviour is akin to **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3) and *offspring* [] contains the relative name component for the immediate descendents of *name.*

If *traverse* is 1, then the behaviour is akin to **[pmtraversepmns](https://linux.die.net/man/3/pmtraversepmns)** (3) and *offspring* [] contains the absolute names of all dynamic metrics that are decendents of *name* .

The resulting list of pointers *offspring* **and** the values (the names) that the pointers reference will have been allocated by **pmdaChildren** with a single call to **malloc** (3C), and the caller of **pmdaChildren** will call **free** ( *offspring* ) to release the space when it is no longer required. The same holds true for the *status* array.

## Diagnostics

**pmdaChildren** returns **PM_ERR_NAME** if the name is not recognized or cannot be translated, otherwise the number of descendent metric names found.

## Caveat

The PMDA must be using **PMDA_PROTOCOL_4** or later, as specified in the call to **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3) or **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3).

## See Also

**[pmapi](https://linux.die.net/man/3/pmapi)** (3), **[pmda](https://linux.die.net/man/3/pmda)** (3), **[pmdadaemon](https://linux.die.net/man/3/pmdadaemon)** (3), **[pmdadso](https://linux.die.net/man/3/pmdadso)** (3), **[pmdamain](https://linux.die.net/man/3/pmdamain)** (3), **[pmgetchildren](https://linux.die.net/man/3/pmgetchildren)** (3) and **[pmtraversepmns](https://linux.die.net/man/3/pmtraversepmns)** (3).