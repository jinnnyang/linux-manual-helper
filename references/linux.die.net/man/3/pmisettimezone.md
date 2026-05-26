---
title: pmisettimezone(3) - Linux man page
source: "https://linux.die.net/man/3/pmisettimezone"
---

# pmisettimezone(3) - Linux man page

## Name

**pmiSetTimezone** - set the source timezone for a LOGIMPORT archive

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**int pmiSetTimezone(const char *** *value* **);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**pmiSetTimezone($** *value* **);**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiSetTimezone** sets the source timezone in the current context to be *value* .

In the absence of a call to **pmiSetTimezone** the source timezone defaults to the timezone of the localhost.

## Diagnostics

**pmiSetTimezone** returns zero on success else a negative value that can be turned into an error message by calling **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3).

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3), **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3), **[pmisethostname](https://linux.die.net/man/3/pmisethostname)** (3) and **[pmistart](https://linux.die.net/man/3/pmistart)** (3).

## Referenced By

**[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3), **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3)