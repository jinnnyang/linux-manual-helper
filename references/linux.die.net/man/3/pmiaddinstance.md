---
title: pmiaddinstance(3) - Linux man page
source: "https://linux.die.net/man/3/pmiaddinstance"
---

# pmiaddinstance(3) - Linux man page

## Name

**pmiAddInstance** - add an element to an instance domain in a LOGIMPORT context

## C Synopsis

**#include <pcp/pmapi.h>  
#include <pcp/impl.h>  
#include <pcp/import.h>**

**int pmiAddInstance(pmInDom** *indom* **, const char *** *instance* **, int** *inst* **);**

**cc ... -lpcp_import -lpcp**

## Perl SYNOPSIS

**use PCP::LogImport;**

**pmiAddInstance($** *indom* **, $** *instance* **, $** *inst* **);**

## Description

As part of the Performance Co-Pilot Log Import API (see **[logimport](https://linux.die.net/man/3/logimport)** (3)), **pmiAddInstance** adds a new element to the instance domain identified by *indom* .

*indom* would normally be constructed using the **pmInDom_build** macro, e.g. pmInDom_build(PMI_DOMAIN,0) for the first instance domain in the Performance Metrics Domain PMI_DOMAIN (which is the default for all meta data created by the LOGIMPORT library).

The new instance must have both an external name ( *instance* ) and an internal instance identifier ( *inst* ) that is unique across all instances in the *indom* instance domain. There is a special ''uniqueness rule'' for *instance* that is imposed by **[pmlookupindom](https://linux.die.net/man/3/pmlookupindom)** (3), namely that the external instance name must be unique in the leading non-space characters, e.g. the instance names ''foo'' and ''foo bar'' are considered the same by this rule and not allowed in the same instance domain, but ''foo'' and ''foobar'' would be allowed.

Once defined, the external instance name can be used in calls to **[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3) and/or **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3) with the name of a metric defined over the same instance domain.

## Diagnostics

**pmiAddInstance** returns zero on success else a negative value that can be turned into an error message by calling **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3).

## See Also

**[logimport](https://linux.die.net/man/3/logimport)** (3), **[pmiaddmetric](https://linux.die.net/man/3/pmiaddmetric)** (3), **[pmierrstr](https://linux.die.net/man/3/pmierrstr)** (3), **[pmigethandle](https://linux.die.net/man/3/pmigethandle)** (3), **[pmiputvalue](https://linux.die.net/man/3/pmiputvalue)** (3) and **[pmlookupindom](https://linux.die.net/man/3/pmlookupindom)** (3).

## Referenced By

**[pmiputresult](https://linux.die.net/man/3/pmiputresult)** (3), **[pmistart](https://linux.die.net/man/3/pmistart)** (3), **[pmiunits](https://linux.die.net/man/3/pmiunits)** (3), **[pmiwrite](https://linux.die.net/man/3/pmiwrite)** (3)