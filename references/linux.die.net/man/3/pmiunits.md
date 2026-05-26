---
title: pmiunits(3) - Linux man page
source: "https://linux.die.net/man/3/pmiunits"
---

# pmiunits(3) - Linux man page

## Name

**pmiUnits** , **pmiID** , **pmiInDom** - construct core metric data structures

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/import.h>**

**pmID pmiID(int** *domain* **, int** *cluster* **, int** *item* **); pmInDom pmiInDom(int** *domain* **, int** *serial* **); pmUnits pmiUnits(int** *dimSpace* **, int** *dimTime* **, int** *dimCount* **, int** *scaleSpace* **, int** *scaleTime* **, int** *scaleCount* **);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**$pmid = pmiID($** *domain* **, $** *cluster* **, $** *item* **); $indom = pmiInDom($** *domain* **, $** *serial* **); $units = pmiUnits($** *dimSpace* **, $** *dimTime* **, $** *dimCount* **, $** *scaleSpace* **, $** *scaleTime* **, $** *scaleCount* **);**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), these routines provide convenience methods (especially for script use) for constructing **pmID** , **pmInDom** and **pmUnits** structures respectively, to be used in subsequent calls to **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3) and **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3).

Refer to **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3) for a complete description of the values and semantics of the components of a **pmUnits** structure, and hence the valid argument values for **pmiUnits** .

## Diagnostics

None.

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3), **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmiaddinstance](https://linux.die.net/man/3/pmiaddinstance)** (3) and **[pmlookupdesc](https://linux.die.net/man/3/pmlookupdesc)** (3).