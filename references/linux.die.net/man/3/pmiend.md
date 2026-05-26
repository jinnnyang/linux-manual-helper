---
title: "pmiend(3): finish up LOGIMPORT archive - Linux man page"
source: "https://linux.die.net/man/3/pmiend"
---

# pmiend(3) - Linux man page

## Name

**pmiEnd** - finish up a LOGIMPORT archive

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**int pmiEnd(void);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**pmiEnd();**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiEnd** closes the current context, forcing the trailer records to be written to the PCP archive files, and then these files are closed.

In normal operations, an application would include a call to **pmiEnd** at the end of processing for each context created with a call to **[pmistart](https://linux.die.net/man/3/pmistart)** (3).

## Diagnostics

**pmiEnd** returns zero on success else a negative value that can be turned into an error message by calling **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3).

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3) and **[pmistart](https://linux.die.net/man/3/pmistart)** (3).